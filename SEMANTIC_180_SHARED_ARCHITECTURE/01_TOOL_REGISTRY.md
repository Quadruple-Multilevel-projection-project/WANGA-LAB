# 01 — TOOL_REGISTRY
**Project:** SEMANTIC_180_SHARED_ARCHITECTURE  
**Version:** v0.1 (frozen baseline)  
**Status:** DRAFT — not approved for production  
**Branch:** `model2/semantic-180-architecture-v0.1`

## Status semantics
- **PROPOSED** — candidate only; no environment connection or execution verified.
- **CONNECTED** — authenticated integration confirmed in the target environment.
- **TESTED** — a named test was executed and its result recorded.
- **WORKING** — the defined acceptance test passed end-to-end, including persistence and replay.
Statuses are per capability and environment. A tool can be CONNECTED without being TESTED or WORKING.

## Frozen candidate registry

| Candidate | True category | Selected role | Official documentation | Status in this POC |
|---|---|---|---|---|
| Google ADK | Model/application orchestration framework | Constellation Manager candidate | https://google.github.io/adk-docs/ | PROPOSED |
| TinyFish Web Agent / Browser | Hosted web-agent product and browser capabilities; distinguish the agent product from browser infrastructure | Browser scout candidate | https://tinyfish.ai/ and https://github.com/tinyfish-io/tinyfish-mcp-server | PROPOSED for this repository POC; prior conversation reported a two-page fetch test, not reproduced here |
| Playwright | Browser automation library | Browser control adapter | https://playwright.dev/docs/intro | PROPOSED |
| Playwright MCP | MCP interface to Playwright browser actions; not a fleet scheduler | Optional tool interface | https://github.com/microsoft/playwright-mcp | PROPOSED |
| Firecrawl | Web crawling and extraction service | Extractor candidate | https://docs.firecrawl.dev/ | PROPOSED |
| Python standard library | Local deterministic validation/runtime utilities | Evidence contract validator | https://docs.python.org/3/library/ | PROPOSED; no POC validation run recorded in this branch |
| GitHub integration | Repository and branch/file operations | Versioned artifact store for this architecture package | https://docs.github.com/en/rest | CONNECTED + TESTED for repository access, branch inspection, file reads and publication of the seven draft files; not an evidence database |

## Candidates retained in the frozen inventory (not selected for POC)
Browser Use — https://docs.browser-use.com/  
Browserbase — https://docs.browserbase.com/  
Stagehand — https://docs.stagehand.dev/  
Browserless — https://docs.browserless.io/  
Skyvern — https://docs.skyvern.com/  
Apify — https://docs.apify.com/  
Crawl4AI — https://docs.crawl4ai.com/  
Scrapling — https://scrapling.readthedocs.io/  
Bright Data — https://docs.brightdata.com/  
LangGraph — https://docs.langchain.com/oss/python/langgraph/  
CrewAI — https://docs.crewai.com/  
Microsoft Agent Framework — https://learn.microsoft.com/agent-framework/

## POC selection — one candidate per role
1. Manager: Google ADK.
2. Browser scout/control: Playwright (one browser process; no fleet claim).
3. Extraction: Firecrawl.
4. Structure mapping: a deterministic Python transformation module (not an LLM).
5. Independent verification: a separate deterministic Python validator.

The GitHub integration stores versioned architecture artifacts; it is not the evidence database.

## Capability and limitation notes
- ADK coordinates model/application workflows; it does not itself provide browser capacity, durable evidence storage, or source permissions.
- Playwright controls browser instances; it is not a distributed browser-fleet scheduler.
- Firecrawl extracts web content; extraction is not proof that claims are true.
- Python validation can enforce schema and integrity rules; it cannot establish semantic truth by itself.
- Browser concurrency, service quotas, costs, geographic availability, and site-specific access rules are UNKNOWN until measured in the target accounts.

## Evidence policy
No capability is marked WORKING without a reproducible end-to-end acceptance test. No cost, throughput, browser count, or reliability figure is asserted without a dated measurement and method. The earlier conversational report of two successful fetches is retained only as an unverified historical note, not as a current benchmark.
