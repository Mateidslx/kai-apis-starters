/**
 * Zero-dependency Node.js 18+ starter calling RapidAPI Edge SVG Charts & SQL Guard.
 * Usage: RAPIDAPI_KEY="your_key" node examples/node/quickstart.mjs
 */
const RAPIDAPI_KEY = process.env.RAPIDAPI_KEY;
if (!RAPIDAPI_KEY) {
  console.error("Error: set RAPIDAPI_KEY in your environment.");
  process.exit(1);
}

const SQL_HOST = "sql-security-guard-dialect-transpiler.p.rapidapi.com";
const res = await fetch(`https://${SQL_HOST}/v2/sql/safety-audit`, {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": SQL_HOST,
  },
  body: JSON.stringify({
    sql: "SELECT id, email, plan FROM accounts WHERE active = true LIMIT 20;",
    enforce_readonly: true,
  }),
});

if (!res.ok) {
  throw new Error(`HTTP ${res.status}: ${await res.text()}`);
}
console.log(await res.json());
