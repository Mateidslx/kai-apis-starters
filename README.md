# Kai Micro-APIs — Python, Node.js, cURL, n8n & MCP Starters

Runnable **Python**, **Node.js**, **cURL**, **n8n**, and **Model Context Protocol (MCP)** starters for Kai deterministic micro-APIs on RapidAPI. Zero external LLM hallucinations, `<75ms` on Cloudflare Edge endpoints, strict JSON schemas, and free tiers on every suite.

- **Live Developer Portal**: https://kai-docs.kai-apis.workers.dev
- **Full RapidAPI Creator Catalog (15 Public APIs)**: https://rapidapi.com/user/MateiDeSaintLeger

## Verified RapidAPI Hub Suites (`*.p.rapidapi.com`)

| API Listing | Runtime | Free Tier | Key Endpoints | RapidAPI Host |
| :--- | :--- | :--- | :--- | :--- |
| [Edge SVG Charts, Sparklines & KPI Badges](https://rapidapi.com/MateiDeSaintLeger/api/edge-svg-charts-sparklines-kpi-badges-api) | Cloudflare Edge | 250 / mo | `/v1/svg/kpi-card`, `/v1/svg/sparkline`, `/v1/svg/bar-chart` | `edge-svg-charts-sparklines-kpi-badges-api.p.rapidapi.com` |
| [AI Agent Tool-Schema & MCP Validator](https://rapidapi.com/MateiDeSaintLeger/api/ai-agent-tool-schema-mcp-validator-api) | Cloudflare Edge | 200 / mo | `/v1/tools/openapi-to-mcp`, `/v1/tools/validate-call`, `/v1/tools/mock-payload` | `ai-agent-tool-schema-mcp-validator-api.p.rapidapi.com` |
| [Webhook Signature & HMAC Verifier](https://rapidapi.com/MateiDeSaintLeger/api/webhook-signature-hmac-verifier-api) | Cloudflare Edge | 300 / mo | `/v1/webhook/sign`, `/v1/webhook/verify-hmac`, `/v1/webhook/canonicalize-json` | `webhook-signature-hmac-verifier-api.p.rapidapi.com` |
| [SQL Security Guard & Dialect Transpiler](https://rapidapi.com/MateiDeSaintLeger/api/sql-security-guard-dialect-transpiler) | Cloudflare Edge | 150 / mo | `/v2/sql/safety-audit`, `/v2/sql/transpile-format` | `sql-security-guard-dialect-transpiler.p.rapidapi.com` |
| [LLM Prompt Injection Firewall & Token Optimizer](https://rapidapi.com/MateiDeSaintLeger/api/llm-prompt-injection-firewall-token-cost-optimizer) | Cloudflare Edge | 150 / mo | `/v2/tokens/prompt-injection-scan` | `llm-prompt-injection-firewall-token-cost-optimizer.p.rapidapi.com` |
| [EU E-Invoice (Factur-X / UBL 2.1) Validator](https://rapidapi.com/MateiDeSaintLeger/api/eu-e-invoice-factur-x-ubl-validator-api) | FastAPI Gateway | 50 / mo | `/v2/einvoice/validate-ubl`, `/v2/einvoice/xml-to-json` | `eu-e-invoice-factur-x-ubl-validator-api.p.rapidapi.com` |
| [AI Web Scraper & Markdown RAG](https://rapidapi.com/MateiDeSaintLeger/api/ai-web-scraper-markdown-rag) | FastAPI Gateway | 100 / mo | `/v2/rag/web-to-markdown`, `/v1/web/extract-markdown` | `ai-web-scraper-markdown-rag.p.rapidapi.com` |
| [Deterministic PDF Table & CSV Extractor](https://rapidapi.com/MateiDeSaintLeger/api/deterministic-pdf-table-csv-extractor) | FastAPI Gateway | 100 / mo | `/v2/data/html-tables` | `deterministic-pdf-table-csv-extractor.p.rapidapi.com` |

> Additional tools (GDPR PII Redaction, Malformed JSON Repair, B2B Domain Enrichment, Invoice/Cron SLA Verifier, Custom QR Studio, SVG Telemetry Badges, and Unified Dev Suite) are all available on [MateiDeSaintLeger's RapidAPI profile](https://rapidapi.com/user/MateiDeSaintLeger).

## 60-Second Quickstart

Subscribe to the **Basic (Free)** tier on any listing above, then export your key:

```bash
export RAPIDAPI_KEY="YOUR_RAPIDAPI_KEY"
```

### cURL (SQL Safety Guard)

```bash
curl -s -X POST "https://sql-security-guard-dialect-transpiler.p.rapidapi.com/v2/sql/safety-audit" \
  -H "Content-Type: application/json" \
  -H "X-RapidAPI-Key: $RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: sql-security-guard-dialect-transpiler.p.rapidapi.com" \
  -d '{"sql":"SELECT id, email FROM accounts LIMIT 25;","enforce_readonly":true}'
```

### Node.js 18+ (`fetch`)

```bash
node examples/node/quickstart.mjs
```

### Python

```bash
pip install -r examples/python/requirements.txt
python3 examples/python/svg_charts.py
python3 examples/python/agent_tools.py
python3 examples/python/webhook_hmac.py
python3 examples/python/sql_guard.py
python3 examples/python/llm_guardrail.py
python3 examples/python/einvoice_ubl.py
python3 examples/python/rag_extract.py
python3 examples/python/pdf_tables.py
```

### n8n Workflows (`examples/n8n/`)

1. Import any `.json` file from `examples/n8n/` (`Workflows -> Import from File`).
2. Replace `YOUR_RAPIDAPI_KEY` in the **HTTP Request** node.
3. Click **Test Step**.

### MCP Server (`examples/mcp/`)

Run `examples/mcp/kai_rapidapi_mcp_server.py` over stdio (`RAPIDAPI_KEY=... python3 examples/mcp/kai_rapidapi_mcp_server.py`) with Claude Desktop, Cursor, or Antigravity.

## License

MIT — see [LICENSE](LICENSE).
