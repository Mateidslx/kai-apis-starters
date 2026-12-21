"""Starter: Edge SVG Charts & KPI Badges API via RapidAPI."""
import os
import requests

BASE_URL = "https://svg-charts-api.kai-apis.workers.dev"
RAPIDAPI_KEY = os.environ["RAPIDAPI_KEY"]

headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": "svg-charts-api.kai-apis.workers.dev",
}

resp = requests.post(
    f"{BASE_URL}/v1/svg/kpi-card",
    headers=headers,
    json={"label": "MRR", "value": "$12,450", "delta": "+24.1%", "theme": "dark"},
    timeout=15,
)
resp.raise_for_status()
data = resp.json()
print("KPI Card generated:", {k: v for k, v in data.items() if k != "svg_xml"})
