import json
import os
import urllib.request

HOST = "ssl-certificate-dns-domain-health-monitor-api.p.rapidapi.com"
API_KEY = os.environ["RAPIDAPI_KEY"]

req = urllib.request.Request(
    f"https://{HOST}/v2/net/domain-health",
    data=json.dumps({"domain": "example.com"}).encode("utf-8"),
    headers={
        "Content-Type": "application/json",
        "X-RapidAPI-Key": API_KEY,
        "X-RapidAPI-Host": HOST,
    },
    method="POST",
)

with urllib.request.urlopen(req, timeout=15) as resp:
    data = json.loads(resp.read().decode("utf-8"))
    print("grade:", data.get("grade"), "score:", data.get("health_score"), "ssl_valid:", (data.get("ssl") or {}).get("valid"))
