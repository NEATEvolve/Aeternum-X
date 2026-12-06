# Pre-Launch Infrastructure Radar

Baseline sweep: **2026-12-06 (`17:43–17:45 UTC`)**  
Follow-up sweep (`--crtsh` + CertSpotter + passive copycat scans): **2026-12-06 (`20:21–20:34 UTC`)**  
Status: `VERIFIED` *(reproducible via `tools/infra_radar.py`; full follow-up logs in [2026-12-06_osint-and-radar](../Evidence/2026-12-06_osint-and-radar/README.md) and [2026-12-06_gates-and-transmissions](../Evidence/2026-12-06_gates-and-transmissions/README.md))*

## Summary

**No dedicated external campaign infrastructure was detected ahead of the Dec 15–20 "Representative" window.** Across **228** candidate domains (`19` campaign bases × `12` TLDs), **80** authoritative RDAP registry lookups, supplemental Certificate Transparency queries, multi-chain DexScreener searches, **10** Solana Jupiter queries, web-index storefront checks, **`51` passive TikTok handle probes**, and **`119` passive Telegram handle probes**, **zero** active external domains, storefronts, bots, copycat handles, or fresh tokens trace to Arcana Aeternum beyond the three TikTok gates, `t.me/aeternumsecret`, and the dormant Nov 29 Moonshot ticker-squat (`EQZn...moon`).

A full `python tools\infra_radar.py --crtsh` re-run at **`2026-12-06 20:21:12 UTC`** ([raw LF log](../Evidence/2026-12-06_osint-and-radar/infra_radar_2026-12-06.txt)) matched the `17:43 UTC` baseline across DNS (`4 / 228` live), RDAP (`76 / 80` unregistered `404`), TLS (`4` certificates), DexScreener (`6` queries), and Jupiter (`10` queries).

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

## 2. Certificate Transparency (`crt.sh` & CertSpotter)

- **Initial baseline (`17:40–17:41 UTC`):** All `7` `crt.sh` wildcard patterns failed upstream (`%aeternumsecret%` timed out; remaining `6` returned `HTTP 502 Bad Gateway`).
- **Follow-up `--crtsh` run (`20:21 UTC`, 20 s) & paced retry (`20:26 UTC`, 45 s)** — full log in [ct_supplemental_2026-12-06.txt](../Evidence/2026-12-06_osint-and-radar/ct_supplemental_2026-12-06.txt):
  - **`3 / 7` patterns returned `HTTP 200 (raw=0)`:** `%arcanaaeternum%`, `%aeternumsociety%`, `%acceptorregret%` *(supplemental `%codexaeternum%` also returned `200 raw=0`)*.
  - **`4 / 7` patterns returned `HTTP 502` / timeout:** `%aeternumsecret%` (`502` on both runs), `%arcana-aeternum%` (`502` on both runs), `%initiumaeternum%` (timeout -> `502` on 45 s retry), `%aeternumchannel%` (timeout on both runs). Exact queries `aeternum-society.com` and `aeternumsecret.com` also returned `502` on `crt.sh`.
- **Methodology caveat (`%keyword%` dotless false negative — `VERIFIED`):** Wildcard patterns wrapped as `%keyword%` **without a dot** returned **`raw=0`** even for registered domains with active certs: `%aeternumsociety%` -> **`0`** (and `%codexaeternum%` -> **`0`**), whereas exact lookup **`aeternumsociety.com`** (positive control) returned **`HTTP 200 (raw=80, unique=3)`** on `crt.sh` and **`12` issuances** on CertSpotter. Treat `raw=0` from dotless `%keyword%` queries in `tools/infra_radar.py --crtsh` as **inconclusive** rather than proof of non-issuance; verify with exact-domain CertSpotter lookups (or dotted `%.domain.tld` when `crt.sh` is healthy).
- **Supplemental CertSpotter public CT API (`20:26–20:31 UTC`):**
  - **`0` issuances (`HTTP 200`)** on all **`9` core campaign domains**: `aeternumsecret.com`, `aeternumsecret.xyz`, `aeternumsecret.io`, `aeternum-secret.com`, `arcanaaeternum.com`, `arcana-aeternum.com`, `initiumaeternum.com`, `aeternumchannel.com`, and `acceptorregret.com`.
  - **`12` issuances (`HTTP 200`)** on positive control **`aeternumsociety.com`**.
  - Rate limit reached on the next query (`theaeternumchannel.com` -> **`HTTP 429 Too Many Requests`**); probing stopped cleanly with no retry bypass.

---

## 3. Public Storefront, Directory & Bot Checks (Search Index)

Checked via web search (`2026-12-06`, re-checked `20:21–20:34 UTC`):
- **Storefronts / link hubs** (`whop.com`, `linktr.ee`, `carrd.co`, `gumroad.com`, `skool.com`, `beacons.ai`, `patreon.com`): **No indexed pages** matching `aeternumsecret` or the Arcana Aeternum trio. *(Note: unindexed / freshly drafted Whop checkouts behind private links will not appear in search engines until shared.)*
- **Telegram analytics & secondary platforms:** Zero indexed entries for `aeternumsecret` on TGStat, Telemetr, Combot, TLGRM, or Lyzem; zero indexed X/Twitter, Bluesky, Discord invite, Pastebin, Rentry, or Notion pages linked to `aeternumsecret` or a Dec 10 Arcana Aeternum initiation.
- **Companion Telegram bots:** **No indexed public campaign bot links.** Direct passive probe confirmed `@aeternum_bot` exists as a generic bot with an empty description and zero campaign indicators (see §5).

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
- `arcana.aeternum` -> **`1`** match: `EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon` (dormant Nov 29 Moonshot mint; `holders=6`, `liq=$31.49`, unchanged at `20:21 UTC`; see [On-Chain Audit](On-Chain-Audit.md)).
- `initium.aeternum`, `codex.aeternum`, `aeternumsecret`, `aeternum secret`, `aeternum channel`, `aeternum society`, `accept or regret`, `7A-14`, `7A-17` -> **`0`** matches each.

---

## 5. Passive Copycat Handle Scans (`2026-12-06 ~20:22–20:34 UTC`)

To check for the disavowed `"10 December"` Initiation copycat (Post 3) or adjacent campaign handles without logging in or scraping private data:

- **TikTok (`51` candidate handles — `VERIFIED` negative; see [copycat_probe_2026-12-06.json](../Evidence/2026-12-06_gates-and-transmissions/copycat_probe_2026-12-06.json)):** Probed `*.aeternum`, `aeternum.*`, `arcana*`, `initium*`, and `codex*` variants via single passive `GET`. **`39`** returned not found / unavailable; **`12` exist**, and **all `12 / 12` predate November 2026** (`2021-03-12` – `2026-10-08` — unrelated tarot, horology, funeral business, ministry, roleplay, streetwear/spirituality, or empty personal accounts; **0 Nov–Dec 2026 copycats**). Personal contact info from an unrelated pre-campaign bio is excluded.
- **Telegram (`119` unique `t.me/<handle>` slugs — `VERIFIED` negative; see [telegram_copycat_scan_2026-12-06.json](../Evidence/2026-12-06_osint-and-radar/telegram_copycat_scan_2026-12-06.json)):** Probed core variants, white-envelope / non-`.aeternum` Latin prefixes (`albaaeternum`, `luxaeternum`, `ordoaeternum`, `veritasaeternum`, `whiteenvelope`, etc.), and Dec 10 strings. **`97`** unregistered, `0` errors, **`22` existing** — **`0` campaign or Dec 10 matches**. All **`15 / 15`** existing channels (`10`) and groups (`5`) have `/1?embed=1` creation timestamps predating late Nov 2026 (`2021-01-11` – `2026-11-05`); remaining `6` personal accounts and `1` empty bot (`@aeternum_bot`) show no campaign indicators.
- *Open lead (`COMMUNITY-REPORTED`):* Public TikTok comments on `@initium.aeternum` and `@codex.aeternum` describe a `"knockoff white"` envelope page carrying a `"December 10th"` date (no time) and QR code to a ~`400`-member Telegram group (see [gates-and-transmissions README](../Evidence/2026-12-06_gates-and-transmissions/README.md)); because all `51` `.aeternum` variants were negative, any such page likely uses a non-`.aeternum` handle and/or private `t.me/+...` invite link.

---

## Re-Running Future Sweeps

```powershell
# Fast baseline check (DNS + TLS + authoritative RDAP + DexScreener + paced Jupiter)
python tools\infra_radar.py

# Include crt.sh CT queries when healthy (note: dotless %keyword% raw=0 can false-negative;
# corroborate key exact domains directly via CertSpotter or dotted %.domain.tld)
python tools\infra_radar.py --crtsh
```

Recommended re-check dates: **Dec 10**, **Dec 14**, **Dec 15–20** (Representative window), and **Dec 30 – Jan 1**.
