"""Starter: AI RAG Web-to-Markdown Extractor API via RapidAPI."""
import os
import requests

BASE_URL = "https://kai-vps-gateway.kai-apis.workers.dev"
RAPIDAPI_KEY = os.environ["RAPIDAPI_KEY"]

headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": "kai-vps-gateway.kai-apis.workers.dev",
}

resp = requests.post(
    f"{BASE_URL}/v2/rag/web-to-markdown",
    headers=headers,
    json={"url": "https://example.com", "include_links": True},
    timeout=20,
)
resp.raise_for_status()
data = resp.json()
print("Title:", data.get("title"), "| Words:", data.get("word_count"))
