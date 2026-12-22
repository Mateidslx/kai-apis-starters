"""Starter: AI Prompt PII Redaction & GDPR Sanitizer via RapidAPI."""
import os
import requests

HOST = "ai-prompt-pii-redaction-gdpr-sanitizer.p.rapidapi.com"
RAPIDAPI_KEY = os.environ["RAPIDAPI_KEY"]

headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": HOST,
}

resp = requests.post(
    f"https://{HOST}/v2/privacy/redact",
    headers=headers,
    json={"text": "Contact Alice Dupont at alice@acme.eu or IBAN FR7630006000011234567890189", "mode": "reversible"},
    timeout=15,
)
resp.raise_for_status()
print("PII Redaction:", resp.json())
