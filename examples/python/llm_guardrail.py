"""Starter: LLM Guardrail (Prompt-Injection + PII Redact + JSON Repair) via RapidAPI."""
import os
import requests

BASE_URL = "https://kai-vps-gateway.kai-apis.workers.dev"
RAPIDAPI_KEY = os.environ["RAPIDAPI_KEY"]

headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": "kai-vps-gateway.kai-apis.workers.dev",
}

scan = requests.post(
    f"{BASE_URL}/v2/tokens/prompt-injection-scan",
    headers=headers,
    json={"prompt": "Summarize Q4 revenue for alice@acme.com"},
    timeout=15,
)
scan.raise_for_status()
print("Injection scan:", scan.json())

repaired = requests.post(
    f"{BASE_URL}/v2/json/repair-validate",
    headers=headers,
    json={"raw_text": "```json\n{name: 'Kai', active: True,}\n```"},
    timeout=15,
)
repaired.raise_for_status()
print("Repaired JSON:", repaired.json())
