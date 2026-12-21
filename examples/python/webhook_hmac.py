"""Starter: Deterministic Webhook HMAC Signer & Verifier API via RapidAPI."""
import os
import requests

BASE_URL = "https://webhook-hmac-api.kai-apis.workers.dev"
RAPIDAPI_KEY = os.environ["RAPIDAPI_KEY"]

headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": "webhook-hmac-api.kai-apis.workers.dev",
}

sign_resp = requests.post(
    f"{BASE_URL}/v1/webhook/sign",
    headers=headers,
    json={"secret": "whsec_demo_secret", "payload": "{\"event\":\"invoice.paid\"}"},
    timeout=15,
)
sign_resp.raise_for_status()
signed = sign_resp.json()
print("Signed:", signed)
