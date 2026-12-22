"""Starter: SQL Security Guard & Dialect Transpiler via RapidAPI."""
import os
import requests

HOST = "sql-security-guard-dialect-transpiler.p.rapidapi.com"
RAPIDAPI_KEY = os.environ["RAPIDAPI_KEY"]

headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": HOST,
}

resp = requests.post(
    f"https://{HOST}/v2/sql/safety-audit",
    headers=headers,
    json={"sql": "SELECT id, email, plan FROM users WHERE active = true LIMIT 25;", "enforce_readonly": True},
    timeout=15,
)
resp.raise_for_status()
print("SQL Safety Audit:", resp.json())
