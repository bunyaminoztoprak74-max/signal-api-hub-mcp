# Signal Intelligence 10-in-1 API Hub (x402 v2 + Remote MCP)

[![Signal Intelligence Hub MCP connector](https://glama.ai/mcp/connectors/app.vercel.signal-api-hub/signal-intelligence-hub/badges/score.svg)](https://glama.ai/mcp/connectors/app.vercel.signal-api-hub/signal-intelligence-hub)

Ultra-fast (`<1s`), zero-browser JSON intelligence APIs built for **Claude Code, Cursor, Codex & autonomous AI agents (x402 v2 & Remote MCP)**.

### Try Free in 1 Second (No Wallet · No API Key)
```bash
curl -s https://signal-api-hub.vercel.app/api/demo
```
Or click **⚡ Try Live Demo** in your browser at **https://signal-api-hub.vercel.app**

### Ready-to-Use Kits & No-Code Channels
- **Agensi Agent Skill Store (7 Live Skills · starting at `$5`, incl. GEO / AI Search Optimizer):** https://www.agensi.io/creators/bztoprak
- **Complete 5-Skill Pro Bundle (`$29` — Save 43%):** https://www.agensi.io/bundles/complete-intelligence-audit-bundle
- **Telegram Alpha Radar Bot (3 Free Queries/Day · Telegram Stars):** https://t.me/SignalAlphaRadarBot
- **Glama-Verified Remote MCP (`10` tools):** `https://signal-api-hub.vercel.app/api/mcp` ([Glama Listing](https://glama.ai/mcp/connectors/app.vercel.signal-api-hub/signal-intelligence-hub))
- **Live x402scan Listing (`10/10` verified):** https://www.x402scan.com/server/62562078-cc12-4ad8-8b95-418940259ea8
- **Discovery Files:** [llms.txt](https://signal-api-hub.vercel.app/llms.txt) · [agent.json](https://signal-api-hub.vercel.app/.well-known/agent.json) · [openapi.json](https://signal-api-hub.vercel.app/openapi.json)

## Payment Guarantee (`Verify → Fetch → Settle`)
All 10 endpoints support **x402 v2** on **Base Mainnet (`eip155:8453`, USDC)** with **zero API keys and zero subscriptions**. Payments are verified first and **only settled after live upstream data is successfully returned** — callers are never billed on upstream errors.

## 10 Live Endpoints & Tiered Pricing (Base USDC)

| Endpoint | Price (USDC) | Description |
| :--- | :--- | :--- |
| `GET /api/web3` | `$0.005` | Solana/EVM token risk, RugCheck flags, trending tokens, DeFi TVL & GitHub |
| `GET /api/polymarket` | `$0.005` | Live Polymarket YES/NO odds, liquidity & 24h volume movers |
| `GET /api/cve` | `$0.005` | Official US CISA Known Exploited Vulnerabilities (KEV) feed |
| `GET /api/jobs` | `$0.005` | Live remote software, AI & Web3 job listings with salary ranges |
| `GET /api/tenders` | `$0.02` | Official EU TED, UK Contracts Finder (OCDS) & US Grants.gov tenders |
| `GET /api/audit` | `$0.02` | JSON-LD Schema.org product price/stock + live SSL/DNS/SEO tech audit |
| `GET /api/sec` | `$0.02` | Official US SEC EDGAR filings (`10-K`, `10-Q`, `8-K`, `Form 4`) & XBRL financials |
| `GET /api/funding` | `$0.02` | Live Hyperliquid perpetual funding rates (APR) & open interest |
| `GET /api/due-diligence` | `$0.05` | Composite 0–100 Due Diligence bundle (Web3 + SSL/DNS + Funding + CISA CVE) |
| `GET /api/macro-alpha-brief` | `$0.05` | Daily Macro & Crypto Alpha Brief (SEC + Polymarket + Hyperliquid Funding) |

## Quickstart 1: Connect Remote MCP (Claude Desktop / Cursor)
Add to your `claude_desktop_config.json` or Cursor MCP config:
```json
{
  "mcpServers": {
    "signal-intelligence": {
      "url": "https://signal-api-hub.vercel.app/api/mcp"
    }
  }
}
```

## Quickstart 2: Call via x402 v2 (Node.js / Python)
See [examples/x402_client.mjs](examples/x402_client.mjs) and [examples/python_client.py](examples/python_client.py).

## Apify Store Actors (Pay-Per-Event)
Prefer Apify Store? The 4 core engines are also live as Pay-Per-Event Actors:
- [Web3 Protocol Token Risk Signals](https://apify.com/bztoprak2/web3-protocol-token-risk-signals)
- [Public Tenders & Grants Delta API](https://apify.com/bztoprak2/public-tenders-grants-delta-api)
- [JSON-LD Price, Stock & Tech Audit API](https://apify.com/bztoprak2/jsonld-price-stock-tech-audit-api)
- [SEC EDGAR Financials & Filings API](https://apify.com/bztoprak2/sec-edgar-financials-filings-api)

## License
MIT
