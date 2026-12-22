"""Starter: Deterministic PDF Table & CSV Extractor via RapidAPI."""
import os
import requests

HOST = "deterministic-pdf-table-csv-extractor.p.rapidapi.com"
RAPIDAPI_KEY = os.environ["RAPIDAPI_KEY"]

headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": HOST,
}

sample_html = """
<table>
  <thead><tr><th>Item</th><th>Qty</th><th>Unit EUR</th></tr></thead>
  <tbody>
    <tr><td>Edge Plan</td><td>2</td><td>19.00</td></tr>
    <tr><td>Support</td><td>1</td><td>49.00</td></tr>
  </tbody>
</table>
"""

resp = requests.post(
    f"https://{HOST}/v2/data/html-tables",
    headers=headers,
    json={"html_content": sample_html, "table_index": 0},
    timeout=15,
)
resp.raise_for_status()
print("Extracted Table:", resp.json())
