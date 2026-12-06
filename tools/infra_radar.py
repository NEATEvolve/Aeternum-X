#!/usr/bin/env python3
"""Read-only pre-launch infrastructure radar for Arcana Aeternum.

Checks:
  1. Public DNS resolution (A/AAAA) for candidate campaign domains
  2. Authoritative RDAP registration & last-changed timestamps (sequential/paced)
  3. TLS certificate issuer, SANs, and validity dates on live domains
  4. Multi-chain DexScreener token/pair search
  5. Solana Jupiter Lite API recent token search (paced to avoid 429s)
  6. Optional crt.sh Certificate Transparency lookup (--crtsh)
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import socket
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

USER_AGENT = "Aeternum-X/1.0 (read-only passive OSINT)"

CANDIDATE_BASES = (
    "aeternumsecret",
    "aeternum-secret",
    "arcanaaeternum",
    "arcana-aeternum",
    "initiumaeternum",
    "initium-aeternum",
    "codexaeternum",
    "codex-aeternum",
    "aeternumchannel",
    "theaeternumchannel",
    "aeternumsociety",
    "aeternum-society",
    "societyaeternum",
    "thesocietyaeternum",
    "aeternuminitiation",
    "aeternumgate",
    "invitationgate",
    "acceptorregret",
    "accept-or-regret",
)

CANDIDATE_TLDS = ("com", "xyz", "org", "net", "io", "gg", "co", "site", "app", "club", "shop", "vip")

CORE_RDAP_BASES = (
    "aeternumsecret",
    "aeternum-secret",
    "arcanaaeternum",
    "arcana-aeternum",
    "initiumaeternum",
    "initium-aeternum",
    "codexaeternum",
    "aeternumchannel",
    "theaeternumchannel",
    "aeternumsociety",
    "aeternum-society",
    "societyaeternum",
    "aeternuminitiation",
    "aeternumgate",
    "invitationgate",
    "acceptorregret",
)
CORE_RDAP_TLDS = ("com", "net", "org", "xyz", "io")

RDAP_ENDPOINTS = {
    "com": "https://rdap.verisign.com/com/v1/domain/",
    "net": "https://rdap.verisign.com/net/v1/domain/",
    "org": "https://rdap.publicinterestregistry.org/rdap/domain/",
    "io": "https://rdap.identitydigital.services/rdap/domain/",
    "xyz": "https://rdap.centralnic.com/xyz/domain/",
    "site": "https://rdap.centralnic.com/site/domain/",
    "vip": "https://rdap.nic.vip/domain/",
}

CRTSH_PATTERNS = (
    "%aeternumsecret%",
    "%arcanaaeternum%",
    "%arcana-aeternum%",
    "%initiumaeternum%",
    "%aeternumchannel%",
    "%aeternumsociety%",
    "%acceptorregret%",
)

DEX_QUERIES = (
    "aeternumsecret",
    "arcana.aeternum",
    "initium.aeternum",
    "codex.aeternum",
    "arcana aeternum",
    "accept or regret",
)

JUP_QUERIES = (
    "arcana.aeternum",
    "initium.aeternum",
    "codex.aeternum",
    "aeternumsecret",
    "aeternum secret",
    "aeternum channel",
    "aeternum society",
    "accept or regret",
    "7A-14",
    "7A-17",
)


def build_ssl_context() -> ssl.SSLContext:
    if certifi is not None:
        return ssl.create_default_context(cafile=certifi.where())
    return ssl.create_default_context()


SSL_CTX = build_ssl_context()


def fetch_json(url: str, timeout: int = 12, accept: str = "application/json") -> object:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": accept})
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def resolve_one(domain: str) -> tuple[str, list[str]]:
    try:
        infos = socket.getaddrinfo(domain, None, proto=socket.IPPROTO_TCP)
        ips = sorted({row[4][0] for row in infos})
        return domain, ips
    except socket.gaierror:
        return domain, []


def scan_dns() -> list[str]:
    domains = [f"{b}.{t}" for b in CANDIDATE_BASES for t in CANDIDATE_TLDS]
    print(f"=== DNS RESOLUTION ({len(domains)} candidate domains) ===")
    live: list[str] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=24) as pool:
        for dom, ips in pool.map(resolve_one, domains):
            if ips:
                print(f"  LIVE: {dom:<30s} -> {', '.join(ips)}")
                live.append(dom)
    print(f"total_live_dns={len(live)}\n")
    return live


def inspect_tls(live_domains: list[str]) -> None:
    if not live_domains:
        return
    print(f"=== TLS CERTIFICATES ON LIVE DOMAINS ({len(live_domains)}) ===")
    for dom in live_domains:
        try:
            with socket.create_connection((dom, 443), timeout=6) as sock:
                with SSL_CTX.wrap_socket(sock, server_hostname=dom) as ssock:
                    cert = ssock.getpeercert()
            issuer = dict(x[0] for x in cert.get("issuer", ())).get("organizationName", "?")
            nb = cert.get("notBefore", "?")
            na = cert.get("notAfter", "?")
            sans = [v for k, v in cert.get("subjectAltName", ()) if k == "DNS"][:5]
            print(f"  {dom:<26s} | notBefore={nb} | notAfter={na} | issuer={issuer} | sans={sans}")
        except Exception as exc:
            print(f"  {dom:<26s} | TLS ERR: {exc}")
    print()


def extract_registrar(rdap_json: dict) -> str:
    for ent in rdap_json.get("entities") or []:
        if "registrar" in (ent.get("roles") or []):
            vcard = ent.get("vcardArray") or []
            if len(vcard) >= 2 and isinstance(vcard[1], list):
                for item in vcard[1]:
                    if isinstance(item, list) and len(item) >= 4 and item[0] == "fn":
                        return str(item[3])
    return "?"


def scan_rdap(live_domains: list[str]) -> None:
    targets = sorted(
        set(live_domains) | {f"{b}.{t}" for b in CORE_RDAP_BASES for t in CORE_RDAP_TLDS}
    )
    print(f"=== AUTHORITATIVE RDAP CHECK ({len(targets)} domains, reporting registered/errors) ===")
    unreg_count = 0
    for dom in targets:
        tld = dom.rsplit(".", 1)[-1]
        base_url = RDAP_ENDPOINTS.get(tld, "https://rdap.org/domain/")
        url = base_url + urllib.parse.quote(dom)
        try:
            j = fetch_json(url, timeout=8, accept="application/rdap+json, application/json")
            events = {e.get("eventAction"): e.get("eventDate") for e in j.get("events", [])}
            nss = [n.get("ldhName", "") for n in j.get("nameservers", [])][:3]
            reg = str(events.get("registration", "?"))
            chg = str(events.get("last changed", "?"))
            registrar = extract_registrar(j)
            flag = " [RECENT!]" if reg.startswith(("2026-10", "2026-11", "2026-12", "2027-")) else ""
            print(f"  REGISTERED{flag}: {dom:<26s} | created={reg} | changed={chg} | reg={registrar} | ns={nss}")
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                unreg_count += 1
                if dom in live_domains:
                    print(f"  LIVE-BUT-404: {dom}")
            else:
                print(f"  HTTP {exc.code:<3d}    : {dom:<26s} ({tld})")
        except Exception as exc:
            print(f"  ERR         : {dom:<26s} ({type(exc).__name__}: {exc})")
        time.sleep(0.15)
    print(f"unregistered_404_count={unreg_count}\n")


def scan_crtsh(timeout: int) -> None:
    print(f"=== CERTIFICATE TRANSPARENCY (crt.sh, timeout={timeout}s) ===")
    for pat in CRTSH_PATTERNS:
        url = "https://crt.sh/?q=" + urllib.parse.quote(pat) + "&output=json"
        try:
            rows = fetch_json(url, timeout=timeout)
            seen: dict[str, str] = {}
            for row in rows:
                nv = (row.get("name_value") or "").replace("\n", ", ")
                ts = row.get("entry_timestamp") or row.get("not_before") or ""
                if nv not in seen or ts > seen[nv]:
                    seen[nv] = ts
            print(f"  {pat:<22s} -> raw={len(rows)} unique={len(seen)}")
            for nv, ts in sorted(seen.items(), key=lambda x: x[1], reverse=True)[:10]:
                flag = " [RECENT!]" if ts.startswith(("2026-11", "2026-12", "2027-")) else ""
                print(f"    [{ts}]{flag} {nv}")
        except Exception as exc:
            print(f"  {pat:<22s} -> ERR: {exc}")
    print()


def scan_dexscreener() -> None:
    print("=== DEXSCREENER MULTI-CHAIN SEARCH ===")
    for q in DEX_QUERIES:
        try:
            j = fetch_json("https://api.dexscreener.com/latest/dex/search?q=" + urllib.parse.quote(q), timeout=10)
            pairs = j.get("pairs") or []
            print(f"  q={q!r}: pairs={len(pairs)}")
            for pr in pairs[:3]:
                bt = pr.get("baseToken") or {}
                liq = (pr.get("liquidity") or {}).get("usd")
                cms = pr.get("pairCreatedAt")
                cs = (
                    dt.datetime.fromtimestamp(cms / 1000, tz=dt.timezone.utc).strftime("%Y-%m-%d")
                    if cms
                    else "?"
                )
                print(
                    f"    - [{pr.get('chainId')}] {bt.get('name')} ({bt.get('symbol')}) "
                    f"addr={bt.get('address')} liq=${liq} created={cs}"
                )
        except Exception as exc:
            print(f"  q={q!r}: ERR {exc}")
    print()


def scan_jupiter(recent_prefixes: tuple[str, ...], delay: float = 2.5) -> None:
    print(f"=== JUPITER LITE API (Solana, highlighting {recent_prefixes}) ===")
    for idx, q in enumerate(JUP_QUERIES):
        if idx > 0:
            time.sleep(delay)
        url = "https://lite-api.jup.ag/tokens/v2/search?query=" + urllib.parse.quote(q)
        res = None
        last_err: Exception | None = None
        for attempt in range(2):
            try:
                res = fetch_json(url, timeout=10)
                break
            except urllib.error.HTTPError as exc:
                last_err = exc
                if exc.code == 429 and attempt == 0:
                    time.sleep(5.0)
                    continue
                break
            except Exception as exc:
                last_err = exc
                break
        if res is None:
            print(f"  q={q!r}: ERR {last_err}")
            continue
        recent = [t for t in res if str(t.get("createdAt") or "").startswith(recent_prefixes)]
        print(f"  q={q!r}: total={len(res)} recent={len(recent)}")
        for t in recent[:5]:
            print(
                f"    - {t.get('id')} | {t.get('name')} ({t.get('symbol')}) "
                f"| lp={t.get('launchpad')} | holders={t.get('holderCount')} "
                f"| liq=${t.get('liquidity')} | created={t.get('createdAt')}"
            )
    print()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--crtsh", action="store_true", help="Also query crt.sh Certificate Transparency logs")
    parser.add_argument("--crtsh-timeout", type=int, default=20, help="Per-query timeout for crt.sh in seconds")
    parser.add_argument("--skip-tokens", action="store_true", help="Skip DexScreener and Jupiter queries")
    args = parser.parse_args()

    print(f"checked_at_utc={dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%SZ')}\n")
    live = scan_dns()
    inspect_tls(live)
    scan_rdap(live)
    if args.crtsh:
        scan_crtsh(args.crtsh_timeout)
    if not args.skip_tokens:
        scan_dexscreener()
        scan_jupiter(("2026-11", "2026-12", "2027-"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
