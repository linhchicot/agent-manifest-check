#!/usr/bin/env python3
"""Validate an agent-manifest.json (Open Agentic Web style). Stdlib only.
Usage: manifest_check.py <url-or-file> [--json]"""
import json, sys, urllib.request

def load(src):
    if src.startswith(("http://","https://")):
        with urllib.request.urlopen(src, timeout=15) as r:
            return json.loads(r.read().decode())
    return json.load(open(src))

def check(m):
    issues, score = [], 100
    def need(cond, msg, pts):
        nonlocal score
        if not cond: issues.append(msg); score -= pts
    need(isinstance(m, dict), "manifest must be a JSON object", 100)
    if not isinstance(m, dict): return 0, issues
    site = m.get("site") or {}
    need(bool(site.get("name") or m.get("name")), "missing site.name", 15)
    need(bool(site.get("description") or m.get("description")), "missing site.description", 10)
    nets = m.get("networks") or []
    need(isinstance(nets, list) and len(nets)>0, "missing networks[]", 25)
    for n in nets if isinstance(nets,list) else []:
        need(bool(n.get("name")), "network missing name", 10)
        need(bool(n.get("front_man")), "network missing front_man", 15)
        need(bool(n.get("hocon")), "network missing hocon file", 15)
        need(bool(n.get("description")), "network missing description", 5)
    need(m.get("version") is not None, "missing version", 10)
    return max(score,0), issues

if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv)>1 else "agent-manifest.json"
    try: m = load(src)
    except Exception as e:
        print(f"FAIL cannot load {src}: {e}"); sys.exit(2)
    score, issues = check(m)
    if "--json" in sys.argv:
        print(json.dumps({"score":score,"issues":issues}))
    else:
        print(f"Score: {score}/100")
        for i in issues: print(f" - {i}")
        if not issues: print(" OK: manifest looks complete")
    sys.exit(0 if score>=80 else 1)
