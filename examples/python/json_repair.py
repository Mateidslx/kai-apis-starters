"""Starter: LLM JSON Repair Schema & Patch Studio via RapidAPI."""
import os
import requests

HOST = "llm-json-repair-schema-patch-studio.p.rapidapi.com"
RAPIDAPI_KEY = os.environ["RAPIDAPI_KEY"]

headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": HOST,
}

resp = requests.post(
    f"https://{HOST}/v2/json/repair-validate",
    headers=headers,
    json={"raw_text": "```json\n{name: 'Kai', active: True,}\n```", "strict_types": False},
    timeout=15,
)
resp.raise_for_status()
print("Repaired JSON:", resp.json())
