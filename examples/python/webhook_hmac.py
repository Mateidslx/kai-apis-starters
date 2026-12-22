"""Starter: Webhook Signature & HMAC Verifier API via RapidAPI."""
import os
import requests

HOST = "webhook-signature-hmac-verifier-api.p.rapidapi.com"
RAPIDAPI_KEY = os.environ["RAPIDAPI_KEY"]

headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": HOST,
}

sign_resp = requests.post(
    f"https://{HOST}/v1/webhook/sign",
    headers=headers,
    json={"secret": "whsec_demo_secret", "payload": "{\"event\":\"invoice.paid\"}"},
    timeout=15,
)
sign_resp.raise_for_status()
print("Signed:", sign_resp.json())
