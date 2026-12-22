import json
import os
import urllib.request

HOST = "link-preview-opengraph-seo-meta-extractor-api.p.rapidapi.com"
API_KEY = os.environ["RAPIDAPI_KEY"]

req = urllib.request.Request(
    f"https://{HOST}/v2/meta/seo-audit",
    data=json.dumps({"url": "https://example.com"}).encode("utf-8"),
    headers={
        "Content-Type": "application/json",
        "X-RapidAPI-Key": API_KEY,
        "X-RapidAPI-Host": HOST,
    },
    method="POST",
)

with urllib.request.urlopen(req, timeout=15) as resp:
    data = json.loads(resp.read().decode("utf-8"))
    print("grade:", data.get("grade"), "seo_score:", data.get("seo_score"), "issues:", len(data.get("issues") or []))
