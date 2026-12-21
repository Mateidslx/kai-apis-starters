"""Starter: AI Agent Tool-Schema & Payload Validator API via RapidAPI."""
import os
import requests

BASE_URL = "https://agent-tools-api.kai-apis.workers.dev"
RAPIDAPI_KEY = os.environ["RAPIDAPI_KEY"]

headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": "agent-tools-api.kai-apis.workers.dev",
}

payload = {
    "schema": {
        "type": "object",
        "required": ["email"],
        "properties": {
            "email": {"type": "string"},
            "limit": {"type": "integer"},
        },
    },
    "arguments": {"email": "dev@acme.com", "limit": "10"},
}

resp = requests.post(f"{BASE_URL}/v1/tools/validate-call", headers=headers, json=payload, timeout=15)
resp.raise_for_status()
print(resp.json())
