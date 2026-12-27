import urllib.request, time, json, datetime
targets = [
    ("arnabx-ai-studio", "https://arnabdas789.github.io/arnabx-ai-studio/"),
    ("arnabx-algo-lab", "https://arnabdas789.github.io/arnabx-algo-lab/"),
    ("arnabx-arch-lab", "https://arnabdas789.github.io/arnabx-arch-lab/"),
    ("arnabx-aspect-calc", "https://arnabdas789.github.io/arnabx-aspect-calc/"),
    ("arnabx-base-conv", "https://arnabdas789.github.io/arnabx-base-conv/"),
    ("arnabx-chmod-calc", "https://arnabdas789.github.io/arnabx-chmod-calc/"),
    ("arnabx-cloud-studio", "https://arnabdas789.github.io/arnabx-cloud-studio/"),
    ("arnabx-color-studio", "https://arnabdas789.github.io/arnabx-color-studio/"),
    ("arnabx-cron-studio", "https://arnabdas789.github.io/arnabx-cron-studio/"),
    ("arnabx-cyber-vault", "https://arnabdas789.github.io/arnabx-cyber-vault/"),
    ("arnabx-data-forge", "https://arnabdas789.github.io/arnabx-data-forge/"),
    ("arnabx-devlog", "https://arnabdas789.github.io/arnabx-devlog/"),
    ("arnabx-devops-cockpit", "https://arnabdas789.github.io/arnabx-devops-cockpit/"),
    ("arnabx-diff-lab", "https://arnabdas789.github.io/arnabx-diff-lab/"),
    ("arnabx-docs", "https://arnabdas789.github.io/arnabx-docs/"),
    ("arnabx-ecosystem-hub", "https://arnabdas789.github.io/arnabx-ecosystem-hub/"),
    ("arnabx-git-graph", "https://arnabdas789.github.io/arnabx-git-graph/"),
    ("arnabx-gradient-lab", "https://arnabdas789.github.io/arnabx-gradient-lab/"),
    ("arnabx-html-min", "https://arnabdas789.github.io/arnabx-html-min/"),
    ("arnabx-http-codes", "https://arnabdas789.github.io/arnabx-http-codes/"),
    ("arnabx-ip-subnet", "https://arnabdas789.github.io/arnabx-ip-subnet/"),
    ("arnabx-jwt-lab", "https://arnabdas789.github.io/arnabx-jwt-lab/"),
    ("arnabx-keycode-lab", "https://arnabdas789.github.io/arnabx-keycode-lab/"),
    ("arnabx-lorem-gen", "https://arnabdas789.github.io/arnabx-lorem-gen/"),
    ("arnabx-math-engine", "https://arnabdas789.github.io/arnabx-math-engine/"),
    ("arnabx-md-studio", "https://arnabdas789.github.io/arnabx-md-studio/"),
    ("arnabx-nexus", "https://arnabdas789.github.io/arnabx-nexus/"),
    ("arnabx-parser-lab", "https://arnabdas789.github.io/arnabx-parser-lab/"),
    ("arnabx-perf-lab", "https://arnabdas789.github.io/arnabx-perf-lab/"),
    ("arnabx-qr-forge", "https://arnabdas789.github.io/arnabx-qr-forge/"),
    ("arnabx-rot-cipher", "https://arnabdas789.github.io/arnabx-rot-cipher/"),
    ("arnabx-sentinel", "https://arnabdas789.github.io/arnabx-sentinel/"),
    ("arnabx-slug-forge", "https://arnabdas789.github.io/arnabx-slug-forge/"),
    ("arnabx-svg-forge", "https://arnabdas789.github.io/arnabx-svg-forge/"),
    ("arnabx-time-zone", "https://arnabdas789.github.io/arnabx-time-zone/"),
    ("arnabx-ui-kit", "https://arnabdas789.github.io/arnabx-ui-kit/"),
    ("arnabx-uuid-lab", "https://arnabdas789.github.io/arnabx-uuid-lab/"),
    ("arnabx-webhook-lab", "https://arnabdas789.github.io/arnabx-webhook-lab/"),
    ("arnabx-yaml-json", "https://arnabdas789.github.io/arnabx-yaml-json/"),
    ("awesome-github-profile-templates", "https://arnabdas789.github.io/awesome-github-profile-templates/")
]
res = []
for n, url in targets:
    t0 = time.time()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent":"ArnabX-Sentinel"}), timeout=8) as r:
            res.append({"name":n,"url":url,"status":r.status,"latency_ms":int((time.time()-t0)*1000),"healthy":r.status==200})
    except Exception:
        res.append({"name":n,"url":url,"status":0,"latency_ms":0,"healthy":False})
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
rep = {"updated_at":now,"total":len(res),"online":sum(1 for x in res if x["healthy"]),"services":res}
json.dump(rep, open("status.json","w"), indent=2)
rows = "\n".join(f"| {'🟢' if x['healthy'] else '🔴'} | [{x['name']}]({x['url']}) | `{x['status']}` | `{x['latency_ms']}ms` |" for x in res)
open("README.md","w").write(f"# 🛰️ ArnabX Sentinel ({rep['online']}/{rep['total']} Online)\n*Last Checked: {now}*\n\n| State | Service | HTTP | Latency |\n| :--- | :--- | :---: | :---: |\n{rows}\n")
print(f"✅ Audited {rep['online']}/{rep['total']} services!")
