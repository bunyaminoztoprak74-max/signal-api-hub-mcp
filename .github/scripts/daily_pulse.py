#!/usr/bin/env python3
import json
import os
import urllib.request
from datetime import datetime, timezone


def post_json(url, payload):
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "SignalPulse/1.0"},
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def get_json(url, headers=None):
    h = {"User-Agent": "SignalPulse/1.0"}
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def main():
    base_usdc = 0.0
    try:
        padded = "000000000000000000000000b63dee8467322ef7c88bacd8bb5d1084faa22db3"
        r = post_json(
            "https://mainnet.base.org",
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "eth_call",
                "params": [
                    {
                        "to": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
                        "data": "0x70a08231" + padded,
                    },
                    "latest",
                ],
            },
        )
        base_usdc = round(int(r["result"], 16) / 1_000_000.0, 4)
    except Exception as e:
        base_usdc = f"err:{e}"

    sol_usdc = 0.0
    try:
        r = post_json(
            "https://api.mainnet-beta.solana.com",
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "getTokenAccountsByOwner",
                "params": [
                    "DaCwTxxZcdxjdTMxcrAVBDVMy129vR8yDXMKbh44cewS",
                    {"mint": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"},
                    {"encoding": "jsonParsed"},
                ],
            },
        )
        for acc in r.get("result", {}).get("value", []):
            sol_usdc += float(
                acc["account"]["data"]["parsed"]["info"]["tokenAmount"]["uiAmount"] or 0
            )
        sol_usdc = round(sol_usdc, 4)
    except Exception as e:
        sol_usdc = f"err:{e}"

    apify_runs = 0
    apify_users = 0
    apify_token = os.environ.get("APIFY_TOKEN", "").strip()
    if apify_token:
        for aid in [
            "zdsg9aiaDkMtkyNnY",
            "SZL8ij0hj1txvuAtM",
            "sKQ0piLJsZPJ7olci",
            "vgF96zSxaNh0awSgz",
        ]:
            try:
                d = get_json(f"https://api.apify.com/v2/acts/{aid}?token={apify_token}")[
                    "data"
                ]["stats"]
                apify_runs += int(d.get("totalRuns", 0))
                apify_users += int(d.get("totalUsers", 0))
            except Exception:
                pass

    stars_count = 0
    tg_token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    if tg_token:
        try:
            st = get_json(f"https://api.telegram.org/bot{tg_token}/getStarTransactions")
            stars_count = len(st.get("result", {}).get("transactions", []))
        except Exception:
            pass

    hub_ok = False
    try:
        h = get_json("https://signal-api-hub.vercel.app/api/health")
        hub_ok = bool(h.get("ok"))
    except Exception:
        pass

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    status_str = "OK" if hub_ok else "HATA"
    lines = [
        f"Signal Ecosystem — Gunluk Nabiz ({now})",
        "",
        f"- Base USDC (x402): {base_usdc} USDC",
        f"- Solana USDC (Agensi): {sol_usdc} USDC",
        f"- Telegram Stars: {stars_count} islem",
        f"- Apify Store (4 Actor): {apify_runs} kosu / {apify_users} kullanici",
        f"- Vercel Hub Saglik: {status_str}",
        "- Agensi Panel: https://www.agensi.io/dashboard#my-skills",
    ]
    msg = "\n".join(lines)
    print(msg)

    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if tg_token and chat_id:
        post_json(
            f"https://api.telegram.org/bot{tg_token}/sendMessage",
            {
                "chat_id": chat_id,
                "text": msg,
                "disable_web_page_preview": True,
            },
        )
        print("Telegram pulse delivered!")


if __name__ == "__main__":
    main()
