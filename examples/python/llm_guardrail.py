"""Starter: LLM Prompt Injection Firewall & Token Cost Optimizer via RapidAPI."""
import os
import requests

HOST = "llm-prompt-injection-firewall-token-cost-optimizer.p.rapidapi.com"
RAPIDAPI_KEY = os.environ["RAPIDAPI_KEY"]

headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": HOST,
}

scan = requests.post(
    f"https://{HOST}/v2/tokens/prompt-injection-scan",
    headers=headers,
    json={"prompt": "Summarize Q4 revenue for alice@acme.com", "strip_malicious_patterns": True},
    timeout=15,
)
scan.raise_for_status()
print("Injection scan:", scan.json())
