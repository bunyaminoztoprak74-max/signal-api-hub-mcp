/**
 * Minimal 15-line x402 v2 discovery & call example for Signal Intelligence API Hub.
 * Run: node examples/x402_client.mjs
 */

const BASE = "https://signal-api-hub.vercel.app";

// 1. Inspect available endpoints & pricing (free)
const health = await fetch(`${BASE}/api/health`).then((r) => r.json());
console.log("Live Hub:", health.version, "| Endpoints:", health.endpoints.length);

// 2. Probe a paid endpoint to receive x402 v2 PAYMENT-REQUIRED header (Base USDC)
const res = await fetch(`${BASE}/api/web3?mode=token_risk&query=JUP&chain=solana`);
console.log("HTTP Status:", res.status, "| PAYMENT-REQUIRED header present:", res.headers.has("payment-required"));
const challenge = await res.json();
console.log("Payment Requirement:", JSON.stringify(challenge.accepts?.[0], null, 2));
