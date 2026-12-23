# Kai Micro-APIs — Python, Node.js, cURL, n8n & MCP Starters

Runnable **Python**, **Node.js**, **cURL**, **n8n**, and **Model Context Protocol (MCP)** starters for all **18 public Kai micro-APIs on RapidAPI**. Zero external LLM hallucinations, `<75ms` on Cloudflare Edge endpoints, strict JSON schemas, and free tiers on every suite.

- **Live Developer Portal**: https://kai-docs.kai-apis.workers.dev
- **RapidAPI Creator Profile**: https://rapidapi.com/user/MateiDeSaintLeger


![Kai Micro-APIs Zero-Chromium OG Card Preview](https://raw.githubusercontent.com/Mateidslx/og-image-generator-no-chromium/main/assets/card-obsidian-dev.png)

## All 18 Live RapidAPI Hub Suites (`*.p.rapidapi.com`)

| # | API Listing | Key Endpoints | RapidAPI Host |
| :--- | :--- | :--- | :--- |
| 1 | [Edge SVG Charts, Sparklines & KPI Badges API](https://rapidapi.com/MateiDeSaintLeger/api/edge-svg-charts-sparklines-kpi-badges-api) | `/v1/svg/kpi-card`, `/v1/svg/sparkline`, `/v1/svg/bar-chart` | `edge-svg-charts-sparklines-kpi-badges-api.p.rapidapi.com` |
| 2 | [AI Agent Tool-Schema & MCP Validator API](https://rapidapi.com/MateiDeSaintLeger/api/ai-agent-tool-schema-mcp-validator-api) | `/v1/tools/openapi-to-mcp`, `/v1/tools/validate-call`, `/v1/tools/mock-payload` | `ai-agent-tool-schema-mcp-validator-api.p.rapidapi.com` |
| 3 | [Webhook Signature & HMAC Verifier API](https://rapidapi.com/MateiDeSaintLeger/api/webhook-signature-hmac-verifier-api) | `/v1/webhook/sign`, `/v1/webhook/verify-hmac`, `/v1/webhook/canonicalize-json` | `webhook-signature-hmac-verifier-api.p.rapidapi.com` |
| 4 | [EU E-Invoice Factur-X & UBL Validator API](https://rapidapi.com/MateiDeSaintLeger/api/eu-e-invoice-factur-x-ubl-validator-api) | `/v2/einvoice/validate-ubl`, `/v2/einvoice/xml-to-json` | `eu-e-invoice-factur-x-ubl-validator-api.p.rapidapi.com` |
| 5 | [SQL Security Guard & Dialect Transpiler](https://rapidapi.com/MateiDeSaintLeger/api/sql-security-guard-dialect-transpiler) | `/v2/sql/safety-audit`, `/v2/sql/transpile-format` | `sql-security-guard-dialect-transpiler.p.rapidapi.com` |
| 6 | [LLM Prompt Injection Firewall & Token Cost Optimizer](https://rapidapi.com/MateiDeSaintLeger/api/llm-prompt-injection-firewall-token-cost-optimizer) | `/v2/tokens/prompt-injection-scan` | `llm-prompt-injection-firewall-token-cost-optimizer.p.rapidapi.com` |
| 7 | [AI Web Scraper & Markdown RAG](https://rapidapi.com/MateiDeSaintLeger/api/ai-web-scraper-markdown-rag) | `/v2/rag/web-to-markdown`, `/v1/web/extract-markdown` | `ai-web-scraper-markdown-rag.p.rapidapi.com` |
| 8 | [Deterministic PDF Table & CSV Extractor](https://rapidapi.com/MateiDeSaintLeger/api/deterministic-pdf-table-csv-extractor) | `/v2/data/html-tables` | `deterministic-pdf-table-csv-extractor.p.rapidapi.com` |
| 9 | [AI Prompt PII Redaction & GDPR Sanitizer](https://rapidapi.com/MateiDeSaintLeger/api/ai-prompt-pii-redaction-gdpr-sanitizer) | `/v2/privacy/redact`, `/v2/privacy/validate-ids` | `ai-prompt-pii-redaction-gdpr-sanitizer.p.rapidapi.com` |
| 10 | [LLM JSON Repair Schema & Patch Studio](https://rapidapi.com/MateiDeSaintLeger/api/llm-json-repair-schema-patch-studio) | `/v2/json/repair-validate` | `llm-json-repair-schema-patch-studio.p.rapidapi.com` |
| 11 | [B2B Domain & Lead Enrichment Engine](https://rapidapi.com/MateiDeSaintLeger/api/b2b-domain-lead-enrichment-engine) | `/v2/b2b/enrich-company`, `/v2/b2b/validate-email` | `b2b-domain-lead-enrichment-engine.p.rapidapi.com` |
| 12 | [Deterministic Invoice Math Cron & SLA Verifier](https://rapidapi.com/MateiDeSaintLeger/api/deterministic-invoice-math-cron-sla-verifier) | `/v2/verify/cron`, `/v2/verify/invoice-math` | `deterministic-invoice-math-cron-sla-verifier.p.rapidapi.com` |
| 13 | [Custom QR Code Generator & Barcode Studio](https://rapidapi.com/MateiDeSaintLeger/api/custom-qr-code-generator-barcode-studio) | `/v1/qr/generate` | `custom-qr-code-generator-barcode-studio.p.rapidapi.com` |
| 14 | [Pure SVG Telemetry Charts Sparklines & Status Badges](https://rapidapi.com/MateiDeSaintLeger/api/pure-svg-telemetry-charts-sparklines-status-badges) | `/v2/viz/svg-badge` | `pure-svg-telemetry-charts-sparklines-status-badges.p.rapidapi.com` |
| 15 | [Kai Developer Utility Suite](https://rapidapi.com/MateiDeSaintLeger/api/kai-developer-utility-suite1) | `/v1/security/headers-audit`, `/v1/health` | `kai-developer-utility-suite1.p.rapidapi.com` |
| 16 | [Dynamic OG Image & Social Card Generator API](https://rapidapi.com/MateiDeSaintLeger/api/dynamic-og-image-social-card-generator-api) | `/v2/og/templates`, `/v2/og/render-svg`, `/v2/og/render-png` | `dynamic-og-image-social-card-generator-api.p.rapidapi.com` |
| 17 | [SSL Certificate, DNS & Domain Health Monitor API](https://rapidapi.com/MateiDeSaintLeger/api/ssl-certificate-dns-domain-health-monitor-api) | `/v2/net/ssl-inspect`, `/v2/net/dns-audit`, `/v2/net/domain-health` | `ssl-certificate-dns-domain-health-monitor-api.p.rapidapi.com` |
| 18 | [Link Preview, OpenGraph & SEO Meta Extractor API](https://rapidapi.com/MateiDeSaintLeger/api/link-preview-opengraph-seo-meta-extractor-api) | `/v2/meta/link-preview`, `/v2/meta/seo-audit` | `link-preview-opengraph-seo-meta-extractor-api.p.rapidapi.com` |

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
python3 examples/python/pii_redact.py
python3 examples/python/json_repair.py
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

## Ecosystem & Benchmarks

- **TensorBlock MCP Index**: [MCP AI Guardrails Server](https://www.tensorblock.co/mcp/servers/github-mateidslx-mcp-ai-guardrails-server-5d64baa4)
- **Official MCP Registry**: `io.github.Mateidslx/mcp-ai-guardrails-server` ([Registry API](https://registry.modelcontextprotocol.io/v0/servers?search=mcp-ai-guardrails-server))
- **Glama Listing (rated B)**: [Inspect & test tools online](https://glama.ai/mcp/servers/Mateidslx/mcp-ai-guardrails-server)
- **Live Benchmarks (111 ms Zero-Chromium OG + 9 MCP Guardrails)**: [Read on DEV.to](https://dev.to/mateidslx/how-i-built-a-zero-chromium-dynamic-og-image-api-111-ms-9-deterministic-mcp-guardrails-for-ai-3o05)
- **All 18 APIs (Free Tiers on RapidAPI)**: [Developer Portal](https://kai-docs.kai-apis.workers.dev) · [Interactive Catalog](https://mateidslx.github.io/kai-apis-starters/)

## License

MIT — see [LICENSE](LICENSE).
