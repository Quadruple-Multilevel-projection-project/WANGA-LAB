#!/usr/bin/env python3
"""Generate branch-local Mermaid maps and append-only index snapshots.

The index remains the navigation source of truth. Generated maps are navigation
artifacts only; they do not assert semantic equivalence or source truth.
"""
from __future__ import annotations
import hashlib, json, os, re, subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(".")
INDEX = Path("johnson_axiom_wiki/NEURAL_WIKIPEDIA_INDEX.md")
MAP_ROOT = Path("johnson_axiom_wiki/diagrams")
REG_ROOT = Path("johnson_axiom_wiki/registries")
ARCHIVE = Path("johnson_axiom_wiki/backup_archive/snapshots")

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def slug(s: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9א-ת]+", "-", s).strip("-").lower()
    return s[:70] or "section"

def parse_sections(text: str):
    lines = text.splitlines()
    start = next((i for i,x in enumerate(lines) if x.strip() == "## מפת הניווט — כל דפי הוויקיפדיה"), None)
    if start is None:
        raise SystemExit("Navigation heading not found; refusing to generate empty maps.")
    sections, current = [], None
    for line in lines[start+1:]:
        if line.startswith("## ") and not line.startswith("### "):
            break
        if line.startswith("### "):
            if current: sections.append(current)
            current = {"title": line[4:].strip(), "items": []}
        elif current:
            for label, target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", line):
                if target.startswith(("http://", "https://", "#", "diagrams/", "registries/", "backup_archive/")):
                    continue
                current["items"].append({"label": label.strip(), "target": target.strip()})
    if current: sections.append(current)
    return sections

def mermaid(title, items):
    safe = title.replace('"', "'")
    out = ["flowchart TD", f'  ROOT["{safe}"]']
    for i, item in enumerate(items, 1):
        node = f"N{i}"
        label = item["label"].replace('"', "'").replace("[", "(").replace("]", ")")
        out.append(f'  {node}["{label}"]')
        out.append(f"  ROOT --> {node}")
    if not items:
        out.append('  EMPTY["No linked pages parsed — review index structure"]')
        out.append("  ROOT --> EMPTY")
    return "\n".join(out) + "\n"

def main():
    if not INDEX.exists():
        raise SystemExit(f"Missing index: {INDEX}")
    raw = INDEX.read_bytes()
    text = raw.decode("utf-8")
    sections = parse_sections(text)
    MAP_ROOT.mkdir(parents=True, exist_ok=True)
    REG_ROOT.mkdir(parents=True, exist_ok=True)
    generated = []
    all_items = []
    for i, sec in enumerate(sections, 1):
        name = f"{i:02d}-{slug(sec['title'])}"
        path = MAP_ROOT / f"{name}.md"
        body = (f"# {sec['title']} — מפת ניווט אוטומטית\n\n"
                f"> Generated from `{INDEX.as_posix()}`. Navigation only; not semantic proof.\n\n"
                f"```mermaid\n{mermaid(sec['title'], sec['items'])}```\n\n"
                "## קישורים שנקראו מן האינדקס\n\n" +
                ("\n".join(f"- [{x['label']}]({x['target']})" for x in sec["items"]) or "- לא נמצאו קישורים במקטע; נדרשת בדיקת מבנה.") + "\n")
        path.write_text(body, encoding="utf-8")
        generated.append({"section": sec["title"], "path": path.as_posix(), "items": len(sec["items"]), "sha256": sha(body.encode())})
        all_items.extend(sec["items"])
    overview = MAP_ROOT / "INDEX-MAP.md"
    overview.write_text(
        "# Neural Wikipedia — מפת האינדקס הכוללת\n\n"
        "> Generated from the current branch's navigation index. Branch-local and versioned.\n\n"
        f"```mermaid\n{mermaid('Neural Wikipedia — all index sections', [{'label':s['title'],'target':s['title']} for s in sections])}```\n\n"
        "## מפות לפי תחום\n\n" +
        "\n".join(f"- [{s['section']}]({Path(s['path']).name}) — {s['items']} קישורים" for s in generated) + "\n",
        encoding="utf-8")
    commit = subprocess.check_output(["git","rev-parse","HEAD"], text=True).strip()
    branch = os.getenv("GITHUB_REF_NAME") or subprocess.check_output(["git","branch","--show-current"], text=True).strip()
    now = datetime.now(timezone.utc).isoformat()
    index_sha = sha(raw)
    registry_path = REG_ROOT / "DIAGRAM_REGISTRY.json"
    registry = json.loads(registry_path.read_text()) if registry_path.exists() else {"schema":"semantic180.diagram-registry.v1","records":[]}
    record_id = f"{branch}@{commit[:12]}"
    if not any(x.get("record_id")==record_id for x in registry["records"]):
        registry["records"].append({
            "record_id":record_id,"branch":branch,"source_commit":commit,"generated_at":now,
            "index_path":INDEX.as_posix(),"index_sha256":index_sha,
            "overview_map":overview.as_posix(),"section_maps":generated,
            "map_scope":"navigation-only","semantic_validation":"not_performed"
        })
    registry_path.write_text(json.dumps(registry,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    # Append-only snapshot folder keyed by source commit. Existing snapshots are never overwritten.
    snap = ARCHIVE / commit
    if not snap.exists():
        snap.mkdir(parents=True)
        (snap / "NEURAL_WIKIPEDIA_INDEX.md").write_bytes(raw)
        snap_maps = snap / "diagrams"
        snap_maps.mkdir()
        for p in sorted(MAP_ROOT.glob("*.md")):
            (snap_maps / p.name).write_bytes(p.read_bytes())
        manifest = {
            "schema":"semantic180.index-snapshot.v1","snapshot_id":record_id,
            "branch":branch,"source_commit":commit,"captured_at":now,
            "index_sha256":index_sha,
            "diagram_files":[{"path":p.relative_to(snap).as_posix(),"sha256":sha(p.read_bytes())} for p in sorted(snap_maps.glob("*.md"))],
            "preservation":"append-only; restore by copying snapshot into a new branch/PR",
            "semantic_validation":"not_performed"
        }
        (snap / "SNAPSHOT_MANIFEST.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    backup_registry_path = REG_ROOT / "BACKUP_REGISTRY.json"
    backups = json.loads(backup_registry_path.read_text()) if backup_registry_path.exists() else {"schema":"semantic180.backup-registry.v1","records":[]}
    if not any(x.get("snapshot_id")==record_id for x in backups["records"]):
        backups["records"].append({
            "snapshot_id":record_id,"branch":branch,"source_commit":commit,
            "snapshot_path":snap.as_posix(),"index_sha256":index_sha,
            "manifest_path":(snap/"SNAPSHOT_MANIFEST.json").as_posix(),
            "restore_mode":"new-branch-or-PR; never overwrite current source",
            "tags":["index","diagrams","branch-snapshot","append-only","semantic180"]
        })
    backup_registry_path.write_text(json.dumps(backups,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Generated {len(generated)} section maps; index sha256={index_sha}; snapshot={snap}")

if __name__ == "__main__":
    main()
