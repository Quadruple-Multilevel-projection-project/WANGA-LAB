#!/usr/bin/env python3
"""Read-only seed builder for the Neural Johnson Repository Graph."""
from __future__ import annotations
import argparse, datetime as dt, hashlib, json, re, time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

UA = "NeuralJohnsonRepositoryGraph/0.1 (+read-only research index)"
TIMEOUT = 12
MAX_TREE_FILES = 20000

def stable_id(prefix, value):
    return prefix + ":" + hashlib.sha256(value.encode("utf-8")).hexdigest()[:16]

def get_json(url):
    req = Request(url, headers={"User-Agent": UA, "Accept": "application/vnd.github+json"})
    with urlopen(req, timeout=TIMEOUT) as response:
        return json.loads(response.read().decode("utf-8")), response.status

def get_html_meta(url):
    req = Request(url, headers={"User-Agent": UA})
    with urlopen(req, timeout=TIMEOUT) as response:
        raw = response.read(500000).decode("utf-8", "replace")
        title = re.search(r"<title[^>]*>(.*?)</title>", raw, re.I | re.S)
        canonical = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)', raw, re.I)
        return {"http_status": response.status, "final_url": response.geturl(),
                "title": re.sub(r"\s+", " ", title.group(1)).strip() if title else None,
                "canonical_url": canonical.group(1) if canonical else None}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--skip-network", action="store_true")
    args = ap.parse_args()
    root = Path(args.root).resolve()
    cfg_path = root / "neural_johnson_repository_graph/config/source_registry.json"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    nodes, edges, observations = [], [], []
    repo_nodes, wix_nodes = {}, {}

    def add_node(node):
        nodes.append(node)

    for repo in cfg["repositories"]:
        name = repo["full_name"]
        rid = stable_id("repo", name.lower())
        repo_nodes[name] = rid
        meta = {"full_name": name, "group": repo["group"], "role": repo["role"],
                "declared_branch": repo["default_branch"], "equivalence": repo["equivalence"]}
        status = "NOT_CHECKED"
        if not args.skip_network:
            try:
                data, code = get_json("https://api.github.com/repos/" + name)
                meta.update({"default_branch_live": data.get("default_branch"),
                             "html_url": data.get("html_url"), "archived": data.get("archived")})
                status = "LIVE_METADATA_READ"
                branch = data.get("default_branch") or repo["default_branch"]
                tree, _ = get_json("https://api.github.com/repos/" + name + "/git/trees/" + quote(branch, safe="") + "?recursive=1")
                entries = tree.get("tree", [])[:MAX_TREE_FILES]
                for item in entries:
                    if item.get("type") != "blob":
                        continue
                    path = item.get("path", "")
                    fid = stable_id("file", name + "/" + path)
                    add_node({"id":fid,"kind":"repository_file","label":path,"url":f"https://github.com/{name}/blob/{branch}/{quote(path)}",
                              "group":repo["group"],"source_status":"TREE_PATH_OBSERVED",
                              "metadata":{"repository":name,"branch":branch,"blob_sha":item.get("sha"),"size":item.get("size")}})
                    edges.append({"id":stable_id("edge",rid+"|contains|"+fid),"source":rid,"target":fid,
                                  "type":"CONTAINS_FILE","status":"OBSERVED_GITHUB_TREE",
                                  "provenance":{"repository":name,"branch":branch}})
                meta["tree_truncated"] = len(tree.get("tree", [])) > MAX_TREE_FILES
                meta["tree_file_count_indexed"] = sum(1 for x in entries if x.get("type")=="blob")
                meta["tree_truncated_by_github"] = bool(tree.get("truncated"))
            except Exception as exc:
                status = "UNKNOWN_RETRIEVAL_FAILED"
                observations.append({"source":name,"status":status,"error":str(exc)[:400]})
        add_node({"id":rid,"kind":"repository","label":name,"url":"https://github.com/"+name,
                  "group":repo["group"],"source_status":status,"metadata":meta})

    for site in cfg["wix_sites"]:
        url = site["url"]
        sid = stable_id("wix", url.rstrip("/"))
        wix_nodes[url] = sid
        meta = {"role":site["role"],"group":site["group"]}
        status = "NOT_CHECKED"
        if not args.skip_network:
            try:
                meta.update(get_html_meta(url))
                status = "PUBLIC_HTTP_READ"
            except Exception as exc:
                status = "UNKNOWN_RETRIEVAL_FAILED"
                meta["error"] = str(exc)[:400]
                observations.append({"source":url,"status":status,"error":str(exc)[:400]})
        add_node({"id":sid,"kind":"wix_site","label":url,"url":url,"group":site["group"],
                  "source_status":status,"metadata":meta})
        for name, rid in repo_nodes.items():
            if next((r for r in cfg["repositories"] if r["full_name"]==name),{}).get("group")==site["group"]:
                edges.append({"id":stable_id("edge",sid+"|publication-of|"+rid),"source":sid,"target":rid,
                              "type":"POTENTIAL_PUBLICATION_INTERFACE","status":"REGISTRY_ASSIGNMENT_NOT_CONTENT_VERIFIED",
                              "provenance":{"registry":"source_registry.json"}})

    # Existing Logic Wiki is read as a catalog, not modified.
    catalog_path = root / cfg["wiki_catalog"]["path"]
    catalog = json.loads(catalog_path.read_text(encoding="utf-8")) if catalog_path.exists() else {"articles":[]}
    article_ids = set()
    for article in catalog.get("articles", []):
        aid = article.get("id")
        if not aid: continue
        article_ids.add(aid)
        nid = stable_id("wiki-article", aid)
        add_node({"id":nid,"kind":"wiki_article","label":article.get("title",aid),
                  "url":article.get("url"),"source_status":"CATALOG_RECORD_READ",
                  "metadata":{"article_id":aid,"category":article.get("category"),
                              "kind":article.get("kind"),"status":article.get("status")}})
        for ref in article.get("sources", []):
            srid = stable_id("source-ref", str(ref))
            if not any(n["id"]==srid for n in nodes):
                add_node({"id":srid,"kind":"source_reference","label":str(ref),
                          "source_status":"REFERENCE_UNRESOLVED","metadata":{"source_ref":ref}})
            edges.append({"id":stable_id("edge",nid+"|source|"+srid),"source":nid,"target":srid,
                          "type":"HAS_SOURCE_REFERENCE","status":"UNRESOLVED_UNTIL_SOURCE_MATCH",
                          "provenance":{"catalog_path":cfg["wiki_catalog"]["path"]}})

    # 360-degree field structural anchors. Domain-specific points are not invented here.
    point_seed_path = root / "neural_johnson_repository_graph/geometry/point_field_seed.json"
    point_field = json.loads(point_seed_path.read_text(encoding="utf-8")) if point_seed_path.exists() else None
    if point_field:
        field_id = point_field["field_id"]
        add_node({"id":field_id,"kind":"abstract_point_field","label":point_field["title"],
                  "source_status":"ARCHITECTURAL_FRAME",
                  "metadata":{"schema_version":point_field["schema_version"],
                              "status":point_field["status"],
                              "coordinate_contract":point_field["coordinate_contract"]}})
        for anchor in point_field.get("anchors", []):
            aid = anchor["anchor_id"]
            add_node({"id":aid,"kind":"abstract_point_anchor","label":anchor["label"],
                      "source_status":anchor["status"],
                      "metadata":{"kind":anchor["kind"],"address":anchor.get("address")}})
            edges.append({"id":stable_id("edge",field_id+"|HAS_POINT_ANCHOR|"+aid),
                          "source":field_id,"target":aid,"type":"HAS_POINT_ANCHOR",
                          "status":"STRUCTURAL_SEED",
                          "provenance":{"registry":"neural_johnson_repository_graph/geometry/point_field_seed.json"}})
        for frame in point_field.get("domain_frames", []):
            frame_id = "semantic180:frame:" + frame["frame_id"]
            add_node({"id":frame_id,"kind":"coordinate_frame","label":frame["frame_id"],
                      "source_status":frame["status"],"metadata":{"frame_id":frame["frame_id"]}})
            edges.append({"id":stable_id("edge",field_id+"|DECLARES_FRAME|"+frame_id),
                          "source":field_id,"target":frame_id,"type":"DECLARES_COORDINATE_FRAME",
                          "status":"FRAME_UNDEFINED_PENDING_SOURCE",
                          "provenance":{"registry":"neural_johnson_repository_graph/geometry/point_field_seed.json"}})

    # Topic-pack nodes are routing labels only, never semantic equivalence claims.
    for pack, terms in cfg.get("topic_packs",{}).items():
        tid = stable_id("topic-pack", pack)
        add_node({"id":tid,"kind":"topic_pack","label":pack,"source_status":"PROJECT_TAXONOMY_SEED",
                  "metadata":{"candidate_terms":terms,"interpretive_status":"ROUTING_ONLY"}})

    compositions = []
    for profile, spec in cfg.get("composition_profiles",{}).items():
        groups = set(spec.get("groups", []))
        members = [n["id"] for n in nodes if n.get("group") in groups and
                   (spec.get("include_wix") or n["kind"] != "wix_site")]
        topic_ids = [stable_id("topic-pack", x) for x in spec.get("topic_packs", [])]
        compositions.append({"id":stable_id("composition",profile),"profile":profile,
                             "members":sorted(set(members)),"topics":spec.get("topics",[]),
                             "topic_pack_ids":topic_ids,"status":"GENERATED_FROM_CONFIG",
                             "notes":"Membership is a configuration, not a claim of semantic equivalence."})

    graph = {"schema_version":"neural-johnson-repository-graph/0.1",
             "generated_at":dt.datetime.now(dt.timezone.utc).isoformat(),
             "nodes":nodes,"edges":edges,"compositions":compositions,"observations":observations}
    out = root / "neural_johnson_repository_graph/output"
    out.mkdir(parents=True,exist_ok=True)
    (out/"repository-graph.json").write_text(json.dumps(graph,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    bridge = {"schema_version":"neural-johnson-wiki-bridge/0.1",
              "catalog_path":cfg["wiki_catalog"]["path"],
              "articles":[{"article_id":a.get("id"),"title":a.get("title"),
                           "source_refs":a.get("sources",[]),"relation_ids":a.get("relations",[]),
                           "graph_node_id":stable_id("wiki-article",a.get("id",""))}
                          for a in catalog.get("articles",[]) if a.get("id")]}
    (out/"logic-wiki-bridge.json").write_text(json.dumps(bridge,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    comp = {"schema_version":"neural-johnson-compositions/0.1","generated_at":graph["generated_at"],
            "compositions":compositions}
    (out/"compositions.json").write_text(json.dumps(comp,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    report = {"generated_at":graph["generated_at"],"repository_count":len(cfg["repositories"]),
              "wix_site_count":len(cfg["wix_sites"]),"wiki_article_count":len(bridge["articles"]),
              "node_count":len(nodes),"edge_count":len(edges),"composition_count":len(compositions),
              "retrieval_failures":len(observations),"status":"SEED_GRAPH_BUILT_WITH_SOURCE_BOUNDARIES"}
    (out/"run-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
