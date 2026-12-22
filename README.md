# Kai Micro-APIs — Starters & Workflow Templates

Runnable **Python**, **Node.js**, **cURL**, and **n8n** starters for the 8 deterministic Kai Micro-API suites on RapidAPI. Zero external LLM dependencies, sub-500ms responses (and `<10ms` on Cloudflare Edge APIs), and strict JSON schemas.

**Live Developer Portal**: https://kai-docs.kai-apis.workers.dev

## Live RapidAPI Hub Listings

- [Edge SVG Charts, Sparklines & KPI Badges](https://rapidapi.com/MateiDeSaintLeger/api/edge-svg-charts-sparklines-kpi-badges-api)
- [AI Agent Tool-Schema & MCP Validator](https://rapidapi.com/MateiDeSaintLeger/api/ai-agent-tool-schema-mcp-validator-api)
- [SQL Security Guard & Dialect Transpiler](https://rapidapi.com/MateiDeSaintLeger/api/sql-security-guard-dialect-transpiler)
- [LLM Prompt Injection Firewall & Token Optimizer](https://rapidapi.com/MateiDeSaintLeger/api/llm-prompt-injection-firewall-token-cost-optimizer)
- [Webhook Signature & HMAC Verifier](https://rapidapi.com/MateiDeSaintLeger/api/webhook-signature-hmac-verifier-api)
- [EU E-Invoice (Factur-X / UBL) Validator](https://rapidapi.com/MateiDeSaintLeger/api/eu-e-invoice-factur-x-ubl-validator-api)

## API Suites Catalog

| Suite | Runtime | Key Endpoints | Primary Use Case |
| :--- | :--- | :--- | :--- |
| **1. Edge SVG Charts & KPI Badges** | Cloudflare Workers (`<10ms`) | `/v1/svg/kpi-card`, `/v1/svg/sparkline`, `/v1/svg/progress-ring`, `/v1/svg/bar-chart`, `/v1/svg/badge` | Crisp SVG charts, sparklines & badges for GitHub, Slack & email digests |
| **2. AI Agent Tool-Schema & Validator** | Cloudflare Workers (`<10ms`) | `/v1/tools/openapi-to-mcp`, `/v1/tools/validate-call`, `/v1/tools/mock-payload` | Convert OpenAPI to MCP tools, coerce/validate LLM tool arguments |
| **3. Deterministic Webhook HMAC** | Cloudflare Workers (`<5ms`) | `/v1/webhook/sign`, `/v1/webhook/verify-hmac`, `/v1/webhook/canonicalize-json` | Stripe/GitHub/Shopify HMAC-SHA256 signing & verification for n8n/Make |
| **4. AI RAG Web, PDF & Table Extractor** | FastAPI (`oracle-vps`) | `/v2/rag/web-to-markdown`, `/v2/rag/chunk-document`, `/v2/data/pdf-extract`, `/v2/data/html-tables` | Clean LLM-ready Markdown, heading-aware chunks & PDF/HTML tables |
| **5. LLM Guardrail & JSON Repair** | FastAPI (`oracle-vps`) | `/v2/tokens/prompt-injection-scan`, `/v2/privacy/redact`, `/v2/json/repair-validate` | Prompt-injection scan, reversible PII redaction & malformed JSON repair |
| **6. SQL Safety Guardrail & Transpiler** | FastAPI (`oracle-vps`) | `/v2/sql/safety-audit`, `/v2/sql/transpile-format`, `/v2/sql/extract-metadata` | Read-only SQL AST guardrail & dialect transpiler for Text-to-SQL agents |
| **7. EU E-Invoice (UBL / Factur-X) & Compliance** | FastAPI (`oracle-vps`) | `/v2/einvoice/validate-ubl`, `/v2/einvoice/xml-to-json`, `/v2/privacy/validate-ids`, `/v2/verify/invoice-math` | EN-16931 UBL/CII validation, Decimal math, EU VAT & IBAN MOD-97 checks |
| **8. B2B Email, Domain DNS/SSL & Enrichment** | FastAPI (`oracle-vps`) | `/v2/b2b/validate-email`, `/v2/b2b/enrich-company`, `/v2/b2b/domain-dns-ssl`, `/v2/b2b/seo-tech-audit` | MX/SPF/DMARC/TLS audit & company tech-stack enrichment |

## 60-Second Quickstart

Set your RapidAPI key from any subscribed listing:

```bash
export RAPIDAPI_KEY="YOUR_RAPIDAPI_KEY"
```

### cURL (Edge SVG KPI Card)

```bash
curl -X POST "https://svg-charts-api.kai-apis.workers.dev/v1/svg/kpi-card" \
  -H "Content-Type: application/json" \
  -H "X-RapidAPI-Key: $RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: svg-charts-api.kai-apis.workers.dev" \
  -d '{"label":"MRR","value":"$12,450","delta":"+24.1%","theme":"dark"}'
```

### Node.js (`fetch`)

```javascript
const res = await fetch("https://kai-vps-gateway.kai-apis.workers.dev/v2/json/repair-validate", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": process.env.RAPIDAPI_KEY,
    "X-RapidAPI-Host": "kai-vps-gateway.kai-apis.workers.dev",
  },
  body: JSON.stringify({ raw_text: "```json\n{name: 'Kai', active: True,}\n```" }),
});
console.log(await res.json());
```

### Python

```bash
pip install -r examples/python/requirements.txt
python examples/python/svg_charts.py
python examples/python/agent_tools.py
python examples/python/webhook_hmac.py
python examples/python/rag_extract.py
python examples/python/llm_guardrail.py
python examples/python/einvoice_ubl.py
```

## n8n HTTP Request Node Setup

1. Import any workflow JSON from `examples/n8n/` into n8n (**Workflows -> Import from File**).
2. Open the **HTTP Request** node and replace `YOUR_RAPIDAPI_KEY` in the `X-RapidAPI-Key` header (or bind an n8n Credential).
3. Click **Test Step** to run immediately.

## License

MIT — see [LICENSE](LICENSE).
