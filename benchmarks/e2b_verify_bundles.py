import json, time, urllib.request, urllib.error

BASE = "https://app-gateway.sorcora.com"
TESTS = [
    ("SKILL.md", "GET", f"{BASE}/SKILL.md", None, 200),
    ("prelaunch", "POST", f"{BASE}/api/bundle/prelaunch", {"url": BASE}, 200),
    ("ci-security", "POST", f"{BASE}/api/bundle/ci-security", {"ecosystem": "npm", "package": "lodash", "version": "4.17.20"}, 200),
    ("reliability", "POST", f"{BASE}/api/bundle/reliability", {"url": BASE}, 200),
    ("neg_empty_post", "POST", f"{BASE}/api/bundle/prelaunch", {}, 400),
]

results = []
for name, method, url, payload, expected in TESTS:
    t0 = time.perf_counter()
    data = json.dumps(payload).encode() if payload is not None else None
    headers = {"User-Agent": "x402-deal-playbook-bench/1.0"}
    if payload is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            status = r.status
            body = r.read()
    except urllib.error.HTTPError as e:
        status = e.code
        body = e.read()
    ms = round((time.perf_counter() - t0) * 1000, 1)
    passed = (status == expected) or (name == "neg_empty_post" and status in (400, 402, 422))
    results.append({"name": name, "status": status, "ms": ms, "bytes": len(body), "pass": passed})

print(json.dumps({"passed": sum(1 for r in results if r["pass"]), "total": len(results), "results": results}, indent=2))
