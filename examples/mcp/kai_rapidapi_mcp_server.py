#!/usr/bin/env python3
"""Minimal stdio JSON-RPC 2.0 MCP Server exposing Kai RapidAPI guardrails & validators."""
import json
import os
import sys
import urllib.error
import urllib.request

TOOLS = {
    "scan_prompt_injection": {
        "host": "llm-prompt-injection-firewall-token-cost-optimizer.p.rapidapi.com",
        "path": "/v2/tokens/prompt-injection-scan",
        "description": "Scan a prompt for jailbreaks, system prompt extraction, or instruction override.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "prompt": {"type": "string"},
                "strip_malicious_patterns": {"type": "boolean", "default": True},
            },
            "required": ["prompt"],
        },
    },
    "audit_sql_safety": {
        "host": "sql-security-guard-dialect-transpiler.p.rapidapi.com",
        "path": "/v2/sql/safety-audit",
        "description": "Audit Text-to-SQL queries for destructive DDL/DML and SQL injection before execution.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "sql": {"type": "string"},
                "enforce_readonly": {"type": "boolean", "default": True},
            },
            "required": ["sql"],
        },
    },
    "verify_webhook_hmac": {
        "host": "webhook-signature-hmac-verifier-api.p.rapidapi.com",
        "path": "/v1/webhook/verify-hmac",
        "description": "Constant-time HMAC-SHA256 webhook verification with replay window.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "secret": {"type": "string"},
                "payload": {"type": "string"},
                "signature": {"type": "string"},
            },
            "required": ["secret", "payload", "signature"],
        },
    },
    "validate_eu_einvoice": {
        "host": "eu-e-invoice-factur-x-ubl-validator-api.p.rapidapi.com",
        "path": "/v2/einvoice/validate-ubl",
        "description": "Validate UBL 2.1 / Factur-X / EN 16931 e-invoice XML with XXE protection.",
        "inputSchema": {
            "type": "object",
            "properties": {"xml": {"type": "string"}},
            "required": ["xml"],
        },
    },
    "extract_web_markdown": {
        "host": "ai-web-scraper-markdown-rag.p.rapidapi.com",
        "path": "/v2/rag/web-to-markdown",
        "description": "Extract clean LLM-ready Markdown from a public URL with SSRF protection.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "url": {"type": "string"},
                "include_links": {"type": "boolean", "default": True},
            },
            "required": ["url"],
        },
    },
}


def call_rapidapi(host: str, path: str, arguments: dict) -> dict:
    api_key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if not api_key:
        return {"error": "RAPIDAPI_KEY environment variable is required."}
    req = urllib.request.Request(
        f"https://{host}{path}",
        data=json.dumps(arguments).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "X-RapidAPI-Key": api_key,
            "X-RapidAPI-Host": host,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return {"error": f"HTTP {exc.code}", "detail": exc.read().decode("utf-8", errors="replace")}


def handle_request(msg: dict):
    method = msg.get("method")
    req_id = msg.get("id")
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "kai-rapidapi-mcp", "version": "1.0.0"},
            },
        }
    if method == "tools/list":
        tool_list = [
            {"name": name, "description": spec["description"], "inputSchema": spec["inputSchema"]}
            for name, spec in TOOLS.items()
        ]
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": tool_list}}
    if method == "tools/call":
        params = msg.get("params", {})
        name = params.get("name")
        spec = TOOLS.get(name)
        if not spec:
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32602, "message": f"Unknown tool: {name}"}}
        res = call_rapidapi(spec["host"], spec["path"], params.get("arguments", {}))
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {"content": [{"type": "text", "text": json.dumps(res, indent=2)}]},
        }
    if req_id is not None:
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    return None


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        msg = json.loads(line)
        resp = handle_request(msg)
        if resp is not None:
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
