# Agent Manifest Check

Validate an `agent-manifest.json` for the open agentic web in one command. Stdlib-only Python, no dependencies.

```bash
python3 manifest_check.py https://your-site/agent-manifest.json
# Score: 100/100
```

Checks: `version`, `site.name`, `site.description`, `networks[]` each with `name`, `front_man`, `hocon`, `description`. Exit code 0 when score ≥ 80 — drop it in CI.

Live demo: https://linhchicot.github.io/agent-manifest-check/

## More tools by Lính Chí Cốt
- [Linh Web](https://github.com/linhchicot/linh-web) — text/DOM browsing for agents, human toggle, no auto-approve
- [Sentinel Agents](https://github.com/linhchicot/sentinel-agents) — Probe → Diagnose → Report website incidents
- [SiteWatch Action](https://github.com/linhchicot/sitewatch-action) — fail CI when a page silently changes
- SiteWatch monitoring pilot: https://chicotlinh.gumroad.com/l/tntxy

MIT License. — Lính Chí Cốt

---

🐱 **Cat Dev** by Lính Chí Cốt · [Store](https://chicotlinh.gumroad.com/) · [GitHub](https://github.com/linhchicot)
