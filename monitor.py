import urllib.request, time, json, datetime

base = "https://arnabdas789." + "github.io/"
targets = [
    ("Master Ecosystem Hub", base + "arnabx-ecosystem-hub/"),
    ("Nexus OS (12-in-1)", base + "arnabx-nexus/"),
    ("Cloud Studio", base + "arnabx-cloud-studio/"),
    ("Profile Suite", base + "awesome-github-profile-templates/"),
    ("AI & Data Studio", base + "arnabx-ai-studio/"),
    ("Cyber Vault", base + "arnabx-cyber-vault/"),
    ("UI Design Kit", base + "arnabx-ui-kit/"),
    ("Webhook & Network Lab", base + "arnabx-webhook-lab/"),
    ("Data Forge SQL", base + "arnabx-data-forge/"),
    ("DevOps Cockpit", base + "arnabx-devops-cockpit/"),
    ("Official Docs Portal", base + "arnabx-docs/"),
    ("Automated DevLog", base + "arnabx-devlog/"),
    ("Arch System Design Lab", base + "arnabx-arch-lab/"),
    ("Parser & Regex Lab", base + "arnabx-parser-lab/"),
    ("Sentinel Status Page", base + "arnabx-sentinel/"),
    ("Git Branch Graph", base + "arnabx-git-graph/"),
    ("Perf & Core Vitals Lab", base + "arnabx-perf-lab/"),
    ("WCAG Color Studio", base + "arnabx-color-studio/"),
    ("Math & Stats Engine", base + "arnabx-math-engine/")
]

results = []
for name, url in targets:
    t0 = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ArnabX-Sentinel/1.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            ms = int((time.time() - t0) * 1000)
            results.append({"name": name, "url": url, "status": r.status, "latency_ms": ms, "healthy": r.status == 200})
    except Exception as e:
        results.append({"name": name, "url": url, "status": 0, "latency_ms": 0, "healthy": False})

now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
report = {"updated_at": now, "total": len(results), "online": sum(1 for x in results if x["healthy"]), "services": results}
json.dump(report, open("status.json", "w"), indent=2)

rows = "\n".join(f"| {'🟢 Operational' if x['healthy'] else '🔴 Down'} | [{x['name']}]({x['url']}) | `{x['status']}` | `{x['latency_ms']} ms` |" for x in results)
readme = f"""# 🛰️ ArnabX Sentinel — Automated SRE Uptime Monitor

Automated health-check & latency monitoring engine auditing all **10 ArnabX Live Cloud Services** every 6 hours via GitHub Actions.

⭐ **If you like automated SRE & DevOps tooling, give this repo a Star!** ⭐

🔗 **Live Status Page:** `{base}arnabx-sentinel/`

### 📊 Live Service Health ({report['online']}/{report['total']} Online)
*Last Checked: {now}*

| State | Service | HTTP | Latency |
| :--- | :--- | :---: | :---: |
{rows}
"""
open("README.md", "w").write(readme)
print(f"✅ Audited {report['online']}/{report['total']} services successfully!")
