import os
import json
import urllib.request

HOST = "dynamic-og-image-social-card-generator-api.p.rapidapi.com"
API_KEY = os.environ["RAPIDAPI_KEY"]

req = urllib.request.Request(
    f"https://{HOST}/v2/og/render-png",
    data=json.dumps({
        "title": "Deterministic Open Graph Cards Without Chromium",
        "subtitle": "Sub-100ms PNG & SVG social previews for Next.js, Astro & AI pipelines",
        "tag": "RELEASE V2",
        "brand": "mateidslx.github.io/kai-apis-starters",
        "template": "obsidian-dev",
        "accent_color": "#38BDF8",
        "output": "base64",
    }).encode("utf-8"),
    headers={
        "Content-Type": "application/json",
        "X-RapidAPI-Key": API_KEY,
        "X-RapidAPI-Host": HOST,
    },
    method="POST",
)

with urllib.request.urlopen(req, timeout=15) as resp:
    payload = json.loads(resp.read().decode("utf-8"))
    print("render_ms:", payload.get("render_ms"), "bytes:", payload.get("bytes"), "b64_len:", len(payload.get("image_base64", "")))
