---
name: workspace-integration-orchestration
description: Use when the user asks to coordinate Language Logic work across GitHub, Wix, Living Brain, CloudMindMaps, mind-map tools, Plugin Creator, or other connected apps; especially when a persistent integration must be distinguished from a tool available only in the current host session.
---

# Workspace Integration Orchestration

## Purpose
Coordinate the Language Logic project across available tools without conflating their responsibilities. This skill does not create OAuth connections, grant permissions, or make an app available in another host. It can only route to tools that the current host actually exposes and that the user has authorized.

## Role boundaries

- **GitHub** — canonical code, version history, issues, pull requests, tests, and source-linked technical records.
- **Wix** — public website hosting and website administration. A published explanatory website is not the language-analysis runtime.
- **Living Brain** — persistent knowledge vault. Read the existing brain/index before capture; write only to a selected, writable brain. Report capture status and do not claim persistence until read-back confirms it.
- **CloudMindMaps** — saved, editable project maps. List existing maps and read a likely match before creating a new one. A map is navigation, not source proof.
- **MindMap AI / DeeplyClear / Mind Maps Generator / Portable Mind Maps** — alternative mapping and export surfaces. Reuse existing maps where possible; preserve IDs on edits; label generated relations as proposed unless source-backed.
- **Plugin Creator** — package and save the Language Logic workflow as a private plugin. It does not deploy the natural-language parser or create a remote MCP server.
- **Universal Plugin Installer** — a separate adaptation path for Codex plugin folders. Use it only when its installer script and target directory are actually available; do not claim installation based on a package archive alone.
- **Semantic 180 Language Anchor** — a source-analysis workflow, not a deployed parsing API.
- **1 Billion Brain Cells** — brain-training games only. Do not use game scores or game mechanics as semantic evidence or as a language-analysis engine.

## Integration procedure

1. Inventory the current host's available tools and installed integrations. Do not assume that a name mentioned by the user is connected.
2. For persistent integrations, require a verified MCP endpoint or app ID, supported authentication, explicit user permission, and a tested request/response path.
3. Keep source data, extracted structures, formal rules, derived results, maps, and user-interface projections separate.
4. For GitHub changes, inspect the default branch, related branches, open pull requests, and target files before editing. Use a feature branch and a draft pull request unless the user explicitly authorizes merging.
5. For Wix changes, update the existing site ID rather than creating a duplicate. Verify the published URL and refresh the site preview after a successful deployment.
6. For Living Brain writes, identify the exact brain and access level first. Capture only project content the user has asked to persist. Read back the saved page or capture status.
7. For map creation, list existing maps first. If the map is only a project plan, state that it is a plan and not evidence of implementation.
8. Report each connection as one of: `AVAILABLE_IN_CURRENT_SESSION`, `PERSISTENTLY_CONNECTED_AND_TESTED`, `PROPOSED`, `NEEDS_AUTHORIZATION`, `NEEDS_ENDPOINT`, or `BLOCKED`.

## Language Logic runtime boundary

The product's intended execution chain is:

`Sentence → source-grounded extraction → formalized logic rules → deterministic validation → structured representation → provenance-aware display`

The WANGA-LAB `logic_engine_v1` README describes a bounded symbolic kernel and explicitly states it is not a natural-language understanding system. Do not say the plugin calls this kernel unless a real API/tool binding has been implemented and verified. A UI walkthrough or a manually annotated sentence is not automatic language analysis.

## Final report

Use a compact integration table with columns: `SYSTEM`, `ROLE`, `CURRENT ACCESS`, `PERSISTENT CONNECTION`, `VERIFICATION`, `NEXT BLOCKER`. State exactly what was read, written, deployed, or tested. Never use “connected” to mean merely “listed in a diagram”.
