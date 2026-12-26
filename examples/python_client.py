"""Minimal Python example for discovering Signal Intelligence x402 v2 endpoints & Remote MCP."""
import json
import urllib.request
import urllib.error

BASE = "https://signal-api-hub.vercel.app"

with urllib.request.urlopen(f"{BASE}/api/mcp") as resp:
    mcp_info = json.loads(resp.read().decode("utf-8"))
    print(f"MCP Server: {mcp_info['name']} | Tools: {mcp_info['toolsCount']}")

try:
    urllib.request.urlopen(f"{BASE}/api/due-diligence?query=JUP&url=https://jup.ag")
except urllib.error.HTTPError as e:
    print(f"Expected x402 challenge -> HTTP {e.code}")
    challenge = json.loads(e.read().decode("utf-8"))
    print("PayTo:", challenge["accepts"][0]["payTo"], "| Atomic USDC:", challenge["accepts"][0]["amount"])
