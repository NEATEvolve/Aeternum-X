#!/usr/bin/env python3
"""Read-only Solana RPC, Jupiter Lite API, and DexScreener check for ARCANA."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

try:
    import certifi
except ImportError:
    certifi = None

DEFAULT_MINT = "EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon"
SOLANA_RPC_URL = "https://api.mainnet-beta.solana.com"
JUPITER_SEARCH_URL = "https://lite-api.jup.ag/tokens/v2/search?query="
DEXSCREENER_TOKEN_URL = "https://api.dexscreener.com/latest/dex/tokens/"
COMPANION_QUERIES = ("initium.aeternum", "codex.aeternum", "aeternumsecret")
USER_AGENT = "Aeternum-X/1.0 (read-only research script)"


def build_ssl_context() -> ssl.SSLContext:
    if certifi is not None:
        return ssl.create_default_context(cafile=certifi.where())
    return ssl.create_default_context()


SSL_CONTEXT = build_ssl_context()


def fetch_json(url: str, payload: dict | None = None, timeout: int = 12) -> object:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"User-Agent": USER_AGENT}
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CONTEXT) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fmt_utc(block_time: int | None) -> str:
    if block_time is None:
        return "unknown"
    return dt.datetime.fromtimestamp(block_time, tz=dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")


def check_mint(mint: str, tx_limit: int, check_companions: bool) -> int:
    print(f"checked_at_utc={dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%SZ')}")
    print(f"mint={mint}\n")

    print("=== SOLANA RPC: getAccountInfo (jsonParsed) ===")
    try:
        acct = fetch_json(
            SOLANA_RPC_URL,
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "getAccountInfo",
                "params": [mint, {"encoding": "jsonParsed"}],
            },
        )
        slot = acct["result"]["context"]["slot"]
        value = acct["result"]["value"]
        info = value["data"]["parsed"]["info"]
        raw_supply = int(info["supply"])
        decimals = int(info["decimals"])
        ui_supply = raw_supply / (10**decimals)
        print(f"slot={slot}")
        print(f"owner={value['owner']}")
        print(f"supply_raw={raw_supply} decimals={decimals} supply_ui={ui_supply:,.0f}")
        print(f"mint_authority={info['mintAuthority']} freeze_authority={info['freezeAuthority']}")
    except Exception as exc:
        print(f"error={exc}")

    # Brief pause to avoid tripping public Solana RPC burst rate limits.
    time.sleep(1.0)

    print("\n=== SOLANA RPC: getSignaturesForAddress ===")
    try:
        sigs = fetch_json(
            SOLANA_RPC_URL,
            {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "getSignaturesForAddress",
                "params": [mint, {"limit": tx_limit}],
            },
        )
        rows = sigs["result"]
        print(f"returned_count={len(rows)} (limit={tx_limit})")
        for row in rows:
            print(f"  {fmt_utc(row.get('blockTime'))} | {row['signature']} | err={row.get('err')}")
    except Exception as exc:
        print(f"error={exc}")

    print("\n=== JUPITER LITE API ===")
    try:
        tokens = fetch_json(JUPITER_SEARCH_URL + urllib.parse.quote(mint))
        if not tokens:
            print("matches=0")
        else:
            t = tokens[0]
            audit = t.get("audit") or {}
            mints = audit.get("devMints") or 0
            migrations = audit.get("devMigrations") or 0
            rate = (migrations / mints * 100.0) if mints else 0.0
            print(f"name={t.get('name')} symbol={t.get('symbol')}")
            print(f"launchpad={t.get('launchpad')} meta_launchpad={t.get('metaLaunchpad')}")
            print(f"partner_config={t.get('partnerConfig')}")
            print(f"dev={t.get('dev')} dev_mints={mints} dev_migrations={migrations} ({rate:.3f}%)")
            print(f"created_at={t.get('createdAt')} updated_at={t.get('updatedAt')}")
            print(
                f"holders={t.get('holderCount')} "
                f"top_holders_pct={audit.get('topHoldersPercentage')}"
            )
            print(
                f"usd_price={t.get('usdPrice')} mcap={t.get('mcap')} "
                f"liquidity={t.get('liquidity')} organic_score={t.get('organicScore')}"
            )
    except Exception as exc:
        print(f"error={exc}")

    print("\n=== DEXSCREENER API ===")
    try:
        dex = fetch_json(DEXSCREENER_TOKEN_URL + urllib.parse.quote(mint))
        pairs = dex.get("pairs")
        print(f"pairs_count={0 if not pairs else len(pairs)}")
    except Exception as exc:
        print(f"error={exc}")

    if check_companions:
        print("\n=== COMPANION HANDLE SEARCH (JUPITER LITE API) ===")
        for query in COMPANION_QUERIES:
            try:
                res = fetch_json(JUPITER_SEARCH_URL + urllib.parse.quote(query))
                print(f"  {query}: matches={len(res)}")
                for item in res[:3]:
                    print(
                        f"    - {item.get('id')} | {item.get('name')} "
                        f"({item.get('symbol')}) | holders={item.get('holderCount')}"
                    )
            except Exception as exc:
                print(f"  {query}: error={exc}")

    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mint", default=DEFAULT_MINT, help="Solana token mint address")
    parser.add_argument("--limit", type=int, default=15, help="Max tx signatures to fetch")
    parser.add_argument(
        "--no-companion",
        action="store_true",
        help="Skip Jupiter searches for companion handles",
    )
    args = parser.parse_args()
    return check_mint(args.mint, args.limit, not args.no_companion)


if __name__ == "__main__":
    sys.exit(main())
