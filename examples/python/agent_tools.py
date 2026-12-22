"""Starter: AI Agent Tool-Schema & MCP Validator API via RapidAPI."""
import os
import requests

HOST = "ai-agent-tool-schema-mcp-validator-api.p.rapidapi.com"
RAPIDAPI_KEY = os.environ["RAPIDAPI_KEY"]

headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": HOST,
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

resp = requests.post(f"https://{HOST}/v1/tools/validate-call", headers=headers, json=payload, timeout=15)
resp.raise_for_status()
print(resp.json())
