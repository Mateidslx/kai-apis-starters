"""Starter: AI Web Scraper & Markdown RAG API via RapidAPI."""
import os
import requests

HOST = "ai-web-scraper-markdown-rag.p.rapidapi.com"
RAPIDAPI_KEY = os.environ["RAPIDAPI_KEY"]

headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": HOST,
}

resp = requests.post(
    f"https://{HOST}/v2/rag/web-to-markdown",
    headers=headers,
    json={"url": "https://example.com", "include_links": True},
    timeout=20,
)
resp.raise_for_status()
data = resp.json()
print("Title:", data.get("title"), "| Words:", data.get("word_count"))
