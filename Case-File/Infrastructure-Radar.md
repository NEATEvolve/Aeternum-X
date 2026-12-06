# Pre-Launch Infrastructure Radar

Baseline sweep: **2026-12-06 (`17:43–17:45 UTC`)**  
Status: `VERIFIED` *(reproducible via `tools/infra_radar.py`)*

## Summary

**No dedicated external campaign infrastructure was detected ahead of the Dec 15–20 "Representative" window.** Across **228** candidate domains (`19` campaign bases × `12` TLDs), **80** authoritative RDAP registry lookups, multi-chain DexScreener searches, **10** Solana Jupiter queries, and web-index storefront checks, **zero** domains, storefronts, bots, or fresh tokens trace to Arcana Aeternum beyond the three TikTok gates, `t.me/aeternumsecret`, and the dormant Nov 29 Moonshot ticker-squat (`EQZn...moon`).

This establishes a clean **before** snapshot to diff against as **Dec 10**, **Dec 15–20**, and **Jan 1, 2027** approach.

---

## 1. Domain DNS, TLS & Authoritative RDAP Sweep

- **DNS scope:** `228` candidate domains (`19` bases: `aeternumsecret`, `aeternum-secret`, `arcanaaeternum`, `arcana-aeternum`, `initiumaeternum`, `initium-aeternum`, `codexaeternum`, `codex-aeternum`, `aeternumchannel`, `theaeternumchannel`, `aeternumsociety`, `aeternum-society`, `societyaeternum`, `thesocietyaeternum`, `aeternuminitiation`, `aeternumgate`, `invitationgate`, `acceptorregret`, `accept-or-regret` × `12` TLDs: `.com`, `.xyz`, `.org`, `.net`, `.io`, `.gg`, `.co`, `.site`, `.app`, `.club`, `.shop`, `.vip`).
- **Authoritative RDAP scope:** `80` core domains checked directly against Verisign (`.com`/`.net`), PIR (`.org`), Identity Digital (`.io`), and CentralNic (`.xyz`).
- **Unregistered (`HTTP 404`):** **`76 / 80`** — including every checked TLD of `aeternumsecret.*`, `arcanaaeternum.*`, `arcana-aeternum.*`, `initiumaeternum.*`, `aeternumchannel.*`, `theaeternumchannel.*`, `societyaeternum.*`, `aeternuminitiation.*`, `aeternumgate.*`, `invitationgate.*`, and `acceptorregret.*`.

### All `4` Registered / Resolving Domains *(All Pre-Existing False Positives)*

| Domain | Resolved IP(s) | RDAP Created (UTC) | Last Changed | Registrar | TLS `notBefore` (Issuer) | Assessment |
| --- | --- | --- | --- | --- | --- | --- |
| `aeternum-society.com` | `172.66.0.70` *(Cloudflare)* | `2024-06-04` | `2026-05-10` | NameCheap, Inc. | `2026-11-08` *(Google Trust Services)* | **Unrelated** — pre-existing private gentlemen's networking club (~2.5 yrs old) |
| `aeternumsociety.com` | `172.66.0.70` *(Cloudflare)* | `2025-03-21` | `2026-03-22` | RegistryGate GmbH (`KASSERVER.COM`) | `2026-11-15` *(Google Trust Services)* | **Unrelated** — shares Cloudflare IP with `aeternum-society.com`; predates campaign by 20 months |
| `codexaeternum.com` | `46.202.146.46` | `2025-02-13` | `2026-01-17` | HOSTINGER operations, UAB | `2026-09-09` *(Let's Encrypt)* | **Unrelated** — Spanish generative-AI software platform |
| `codexaeternum.io` | `13.248.243.5`, `76.223.105.230` | `2025-09-09` | `2026-10-24` | GoDaddy.com, LLC | `2026-09-06` *(GoDaddy.com)* | **Unrelated** — parked GoDaddy domain (>14 months old) |

---

## 2. Certificate Transparency (`crt.sh`)

- Queried `7` wildcard patterns (`%aeternumsecret%`, `%arcanaaeternum%`, `%arcana-aeternum%`, `%initiumaeternum%`, `%aeternumchannel%`, `%aeternumsociety%`, `%acceptorregret%`) on `2026-12-06 17:40–17:41 UTC`.
- **Result:** Unavailable upstream (`%aeternumsecret%` timed out; remaining 6 returned `HTTP 502 Bad Gateway` from `crt.sh`). Retry later with `python tools\infra_radar.py --crtsh`.

---

## 3. Public Storefront & Bot Checks (Search Index)

Checked via web search (`2026-12-06`):
- **Storefronts / link hubs** (`whop.com`, `linktr.ee`, `carrd.co`, `gumroad.com`, `skool.com`, `beacons.ai`, `patreon.com`): **No indexed pages** matching `aeternumsecret` or the Arcana Aeternum trio. *(Note: unindexed / freshly drafted Whop checkouts behind private links will not appear in search engines until shared.)*
- **Companion Telegram bots** (`aeternumsecret_bot`, `aeternum_bot`, `aeternumchannel`): **No indexed public bot links.**

---

## 4. Multi-Chain Token Radar

### DexScreener (`api.dexscreener.com/latest/dex/search`)

| Query | Pairs | Relevant Campaign Matches |
| --- | --- | --- |
| `aeternumsecret` | `0` | None |
| `arcana.aeternum` | `0` | None *(unbonded Moonshot coin has no graduated pair)* |
| `initium.aeternum` | `0` | None |
| `codex.aeternum` | `0` | None |
| `arcana aeternum` | `3` | None *(pre-existing `Farcana (FAR)` BSC 2025-12-13, `Arcana (ARCN)` ETH 2026-06)* |
| `accept or regret` | `30` | None *(generic keyword hits: `Regret`, `No Regrets`, etc.)* |

### Jupiter Lite API (`lite-api.jup.ag/tokens/v2/search`, Solana)

All **10** queries completed cleanly (`1.2–3.0 s` pacing):
- `arcana.aeternum` -> **`1`** match: `EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon` (dormant Nov 29 Moonshot mint; see [On-Chain Audit](On-Chain-Audit.md)).
- `initium.aeternum`, `codex.aeternum`, `aeternumsecret`, `aeternum secret`, `aeternum channel`, `aeternum society`, `accept or regret`, `7A-14`, `7A-17` -> **`0`** matches each.

---

## Re-Running Future Sweeps

```powershell
# Fast baseline check (DNS + TLS + authoritative RDAP + DexScreener + paced Jupiter)
python tools\infra_radar.py

# Include crt.sh Certificate Transparency wildcard queries when crt.sh is healthy
python tools\infra_radar.py --crtsh
```

Recommended re-check dates: **Dec 10**, **Dec 14**, **Dec 15–20** (Representative window), and **Dec 30 – Jan 1**.
