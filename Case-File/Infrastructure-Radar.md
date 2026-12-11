# Pre-Launch Infrastructure Radar

Baseline sweep: **2026-12-06 (`17:43–17:45 UTC`)**  
Follow-up sweep (`--crtsh` + CertSpotter + passive copycat scans): **2026-12-06 (`20:21–20:34 UTC`)**  
Targeted `@core.aeternum` & `aeternumcouncil` sweep: **2026-12-07 (`10:05–10:16 UTC`)**  
December 10 milestone & `Azrael` sweep: **2026-12-10 (`14:04–14:14 UTC`)**  
`Transmission 001` & Post 5 sweep: **2026-12-11 (`11:38–11:46 UTC`)**  
Status: `VERIFIED` *(reproducible via `tools/infra_radar.py`; full logs in [OSINT-And-Radar/2026-12-06](../Evidence/OSINT-And-Radar/2026-12-06/README.md), [Accounts/TikTok-Gates](../Evidence/Accounts/TikTok-Gates/README.md), [OSINT-And-Radar/2026-12-07](../Evidence/OSINT-And-Radar/2026-12-07/README.md), [OSINT-And-Radar/2026-12-10](../Evidence/OSINT-And-Radar/2026-12-10/README.md), and [OSINT-And-Radar/2026-12-11](../Evidence/OSINT-And-Radar/2026-12-11/README.md))*

## Summary

**No dedicated external campaign infrastructure was detected through December 11 following `@core.aeternum`'s `REPRESENTATIVE TRANSMISSION•001` debut and Telegram Posts 4–5.** The Dec 11 sweep (`11:38–11:46 UTC`) checked **`480` domains** (`228` baseline + **`156` new `Transmission 001`/Post 5** + `96` `core`/`azrael`/`council` re-check; `11` live, all pre-campaign false positives), **`153` authoritative RDAP checks** (`142 / 153` `HTTP 404`), **`10 / 10` CertSpotter exact-domain CT `HTTP 200`** (`0` candidate certs), and **`16` Telegram + `10` TikTok** passive handle probes — bringing cumulative Dec 6–11 coverage to **`564` unique candidate domains**, **`220` unique RDAP checks** (`209 / 220` `404`), **`85` unique TikTok**, and **`184` cumulative (`171` unique) Telegram** passive probes with **zero** active external campaign domains, storefronts, bots, or fresh campaign tokens beyond the TikTok network, `t.me/aeternumsecret`, and the now formally disavowed Nov 29 Moonshot ticker-squat (`EQZn...moon`).

A full `python tools\infra_radar.py` baseline re-run at **`2026-12-11 11:39:01 UTC`** ([Dec 11 LF log](../Evidence/OSINT-And-Radar/2026-12-11/infra_radar_2026-12-11.txt); prior [Dec 10](../Evidence/OSINT-And-Radar/2026-12-10/infra_radar_2026-12-10.txt), [Dec 7](../Evidence/OSINT-And-Radar/2026-12-07/infra_radar_2026-12-07.txt) & [Dec 6](../Evidence/OSINT-And-Radar/2026-12-06/infra_radar_2026-12-06.txt) logs) matched the baseline across all DNS (`4 / 228` live) and RDAP (`76 / 80` unregistered `404`); the only TLS delta was unrelated `codexaeternum.com` renewing its expired Let's Encrypt certificate on **`2026-12-10T19:16:26Z`**.

This preserves a clean **before** snapshot to diff against as **Dec 15–20** (primary Representative window) and **Jan 1, 2027** approach.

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
- **Follow-up `--crtsh` run (`20:21 UTC`, 20 s) & paced retry (`20:26 UTC`, 45 s)** — full log in [ct_supplemental_2026-12-06.txt](../Evidence/OSINT-And-Radar/2026-12-06/ct_supplemental_2026-12-06.txt):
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

- **TikTok (`51` candidate handles — `VERIFIED` negative; see [copycat_probe_2026-12-06.json](../Evidence/Accounts/TikTok-Gates/copycat_probe_2026-12-06.json)):** Probed `*.aeternum`, `aeternum.*`, `arcana*`, `initium*`, and `codex*` variants via single passive `GET`. **`39`** returned not found / unavailable; **`12` exist**, and **all `12 / 12` predate November 2026** (`2021-03-12` – `2026-10-08` — unrelated tarot, horology, funeral business, ministry, roleplay, streetwear/spirituality, or empty personal accounts; **0 Nov–Dec 2026 copycats**). Personal contact info from an unrelated pre-campaign bio is excluded.
- **Telegram (`119` unique `t.me/<handle>` slugs — `VERIFIED` negative; see [telegram_copycat_scan_2026-12-06.json](../Evidence/OSINT-And-Radar/2026-12-06/telegram_copycat_scan_2026-12-06.json)):** Probed core variants, white-envelope / non-`.aeternum` Latin prefixes (`albaaeternum`, `luxaeternum`, `ordoaeternum`, `veritasaeternum`, `whiteenvelope`, etc.), and Dec 10 strings. **`97`** unregistered, `0` errors, **`22` existing** — **`0` campaign or Dec 10 matches**. All **`15 / 15`** existing channels (`10`) and groups (`5`) have `/1?embed=1` creation timestamps predating late Nov 2026 (`2021-01-11` – `2026-11-05`); remaining `6` personal accounts and `1` empty bot (`@aeternum_bot`) show no campaign indicators.
- *Note on `@core.aeternum` (`2026-12-07` cross-check):* `@core.aeternum` was **not** included in the Dec 6 `51`-handle Latin-root probe (`0 / 51` entries contained `"core"`), though its `uniqueIdModifyTime` (`2026-12-06T17:49:44Z`) preceded that probe by `2 h 35 m`.
- *Open lead (`CORROBORATED` existence / `COMMUNITY-REPORTED` handle details):* Backfilled `r/ArcanaAeternum` comment `cmt:19tmq5xd9bb1e` (`2026-12-04T20:24:46Z`) corroborates that a fake `"December 10th"` Telegram already existed on Dec 4, aligning with Dec 6 TikTok comments describing a `"knockoff white"` envelope page and ~`400`-member Telegram group ([gates-and-transmissions README](../Evidence/Accounts/TikTok-Gates/README.md), [Dec 7 OSINT](../Evidence/OSINT-And-Radar/2026-12-07/README.md)); any such page likely uses a non-`.aeternum` handle and/or private `t.me/+...` invite link.

---

## 6. Targeted Delta Sweep — `2026-12-07 (10:05–10:16 UTC)` (`VERIFIED`)

Triggered by `@arcana.aeternum` following 4th TikTok account **`@core.aeternum`** (`Core.Aeternum`) and the Dec 6 caption *"the council is formed"*. Full structured logs: [targeted_infra_core_2026-12-07.json](../Evidence/OSINT-And-Radar/2026-12-07/targeted_infra_core_2026-12-07.json) and [telegram_handle_scan_2026-12-07.json](../Evidence/OSINT-And-Radar/2026-12-07/telegram_handle_scan_2026-12-07.json).

- **Baseline `228` DNS / `80` RDAP (`10:05:55 UTC`):** **Unchanged** (`4 / 228` live, `76 / 80` `404`, `4` identical TLS certs; [infra_radar_2026-12-07.txt](../Evidence/OSINT-And-Radar/2026-12-07/infra_radar_2026-12-07.txt)).
- **Targeted `coreaeternum` DNS (`60`) & RDAP (`25`):** `5` bases (`coreaeternum`, `core-aeternum`, `aeternumcore`, `aeternum-core`, `thecoreaeternum`) × `12` TLDs (RDAP on `.com`/`.net`/`.org`/`.io`/`.xyz`). **`56 / 60` NXDOMAIN**, **`21 / 25` RDAP `404`**, and **`4 / 60` live & registered — all `4 / 4` pre-campaign false positives**:

| Domain | Resolved IP(s) | RDAP Created (UTC) | Last Changed (UTC) | Registrar | TLS `notBefore` (Issuer) | Assessment |
| --- | --- | --- | --- | --- | --- | --- |
| `coreaeternum.com` | `3.33.152.147`, `15.197.142.173` | `2013-08-28` | `2025-08-29` | GoDaddy.com, LLC | Apex `:443` timeout | **Unrelated (>13 yrs old)** — HTTP redirects to `https://www.coreaeternum.org/` |
| `coreaeternum.org` | `199.34.228.59` *(Weebly)* | `2013-08-28` | `2026-10-12` | GoDaddy.com, LLC | Apex `2026-10-31` / `www` `2026-10-30` *(Google Trust Services)* | **Unrelated (>13 yrs old)** — pre-existing interfaith/spiritual initiative |
| `aeternumcore.com` | `13.248.169.48`, `76.223.54.146` | `2025-08-04` | `2026-09-13` | Dynadot Inc | Apex `UNRECOGNIZED_NAME` | **Unrelated (~16 mos old)** — Afternic/Sharknames parked domain |
| `aeternumcore.io` | `162.255.119.90` | `2026-09-06` | `2026-09-11` | NameCheap, Inc. | Apex timeout; `www` `2026-11-14` *(Let's Encrypt)* | **Unrelated (~3 mos old; 77 d pre-campaign)** — Namecheap parking page |

- **Targeted `aeternumcouncil` DNS (`24`) & RDAP (`10`):** `aeternumcouncil`, `aeternum-council` × `12` TLDs — **`0 / 24` live** (`100%` NXDOMAIN) and **`10 / 10` RDAP `404`**.
- **Exact-domain CertSpotter CT (`9 / 9` `HTTP 200`, `0` rate limits):** **`0` issuances** on `8` domains (`coreaeternum.com`, `.xyz`, `.io`, `.net`, `core-aeternum.com`, `core-aeternum.xyz`, `aeternumcore.com`, `aeternum-core.com`); **`6` issuances** on positive control **`coreaeternum.org`** (latest `not_before` `2026-10-31T00:35:49Z`, Google Trust Services).
- **Passive Telegram handle probes (`25` unique handles: `9` core + `16` supplemental, `0` errors):** **`22` unregistered**, **`3` existing unrelated (`0` campaign matches)**:
  - `@aeternumcore_bot` — `1`-sub empty channel (`Preview channel`), created `2026-05-20T07:10:59Z` (pre-campaign)
  - `@core_secret` — `255`-sub Russian-language nutrition channel, created `2026-02-03T06:54:39Z` (pre-campaign)
  - `@coresecret` — empty-description personal account *(display name redacted per privacy policy)*
- **Storefronts & Telegram directories:** **`0`** indexed pages matching `core.aeternum`, `coreaeternum`, `aeternumsecret`, or `aeternumcouncil` on `whop.com`, `linktr.ee`, `carrd.co`, `gumroad.com`, `skool.com`, `beacons.ai`, or `patreon.com`; **`0`** directory listings on TGStat, Telemetr, Combot, TLGRM, or Lyzem.
- **Multi-chain tokens:** **`0` new campaign tokens** across DexScreener (`6` targeted queries: `0` pairs on `core.aeternum`/`coreaeternum`/`aeternumcouncil`; `30` generic `core` hits each on `core aeternum` / `aeternum core`) and Jupiter Lite API (`7` paced queries, `0` rate limits). On `arcana.aeternum`, unofficial Nov 29 Moonshot mint `EQZn...moon` was newly indexed on DexScreener (`meteoradbc`, `fdv = $5,058.42`, `volume.h24 = $4.45`) following a single `$4.43` gross curve exit tx #7 (`holders 6 -> 5`, Jupiter liquidity `$31.49 -> $27.04`; details in [On-Chain Audit](On-Chain-Audit.md)).

---

## 7. December 10 Milestone & `Azrael` Sweep — `2026-12-10 (14:04–14:14 UTC)` (`VERIFIED`)

Triggered by the disavowed December 10 milestone and the new `[TRANSMISSION // 7A-16]` keyword **`Azrael`** (`Protocol: Azrael has been invoked.`). Full structured data: [targeted_infra_and_copycat_2026-12-10.json](../Evidence/OSINT-And-Radar/2026-12-10/targeted_infra_and_copycat_2026-12-10.json) and [Dec 10 OSINT README](../Evidence/OSINT-And-Radar/2026-12-10/README.md).

- **Baseline `228` DNS / `80` RDAP (`14:04:27 UTC`):** **Unchanged** (`4 / 228` live pre-campaign false positives, `76 / 80` RDAP `404`; [infra_radar_2026-12-10.txt](../Evidence/OSINT-And-Radar/2026-12-10/infra_radar_2026-12-10.txt)). Only TLS delta: unrelated `codexaeternum.com`'s 90-day Let's Encrypt cert (`2026-09-09`) expired on `2026-12-08`.
- **Re-checked `coreaeternum` (`60` DNS / `25` RDAP) & `aeternumcouncil` (`24` DNS / `10` RDAP):** Unchanged (`4 / 60` pre-campaign false positives on `core`; `0 / 24` live and `10 / 10` `404` on `council`).
- **NEW `Azrael` / `protocolazrael` sweep (`96` DNS / `40` RDAP):** `8` bases (`azraelaeternum`, `azrael-aeternum`, `aeternumazrael`, `aeternum-azrael`, `protocolazrael`, `protocol-azrael`, `azraelprotocol`, `azrael-protocol`) × `12` TLDs (RDAP on `.com`/`.net`/`.org`/`.io`/`.xyz`) — **`0 / 96` live (`100%` NXDOMAIN)** and **`40 / 40` RDAP `404`**. Cumulative coverage across all sweeps: **`408` domains (`8` live, all pre-campaign)** and **`155` RDAP (`147` `404`)**.
- **Exact-domain CertSpotter CT (`10 / 10` `HTTP 200`, clean stop at `HTTP 429` on #11):** **`0` issuances** on `9` candidate domains (`aeternumsecret.com`, `arcanaaeternum.com`, `coreaeternum.com`, `coreaeternum.xyz`, `coreaeternum.io`, `aeternumcouncil.com`, `aeternuminitiation.com`, `azraelaeternum.com`, `azraelaeternum.xyz`); **`6` issuances** on positive control **`coreaeternum.org`** (latest `not_before` `2026-10-31T00:35:49Z`, unchanged). Query #11 (`protocolazrael.com`) returned `HTTP 429 Too Many Requests` and probing halted cleanly without bypass.
- **New passive handle probes (`24` TikTok + `24` Telegram — cumulative `75` TikTok / `168` Telegram, `0` campaign matches):**
  - **TikTok (`24` new: `8` Azrael + `16` Dec 10 / white-envelope / Oct 10):** `22` not found (`statusCode: 10221`), **`2` pre-campaign unrelated** — `@protocolazrael` (created `2025-04-20T02:06:16Z`, `499` fol, `7` videos; personal bio & invite omitted) and `@aeternum.lux` (created `2026-09-29T00:25:23Z`, `3` fol, `0` videos, empty bio).
  - **Telegram (`24` new: `10` Azrael + `14` Dec 10 / white-envelope / Oct 10):** `10 / 10` Azrael unregistered; `12 / 14` Dec 10/Oct 10 unregistered; **`2` existing unrelated** — `@october10th` (empty-description personal account, display name redacted) and `@theotherside10` (`2`-sub channel created `2024-12-09T19:30:52Z`, 2 years pre-campaign).
- **Storefronts & Telegram directories (`14:11 UTC`):** **`0`** indexed pages matching `aeternumsecret`, `core.aeternum`, `arcana.aeternum`, or `protocol azrael` across `whop.com`, `linktr.ee`, `carrd.co`, `gumroad.com`, `skool.com`, `beacons.ai`, and `patreon.com`; **`0`** directory listings on TGStat, Telemetr, Combot, TLGRM, or Lyzem.
- **Multi-chain tokens:** **`0` new campaign tokens** across DexScreener (`core.aeternum`, `coreaeternum`, `aeternumcouncil`, `7A-15`, `7A-16`, `azrael.aeternum`, `azrael aeternum`, `protocol azrael`) and Solana Jupiter Lite API. Unofficial Nov 29 Moonshot mint `EQZn...moon` logged lifetime **tx #8** on `2026-12-10T08:51:28Z` (second full retail exit cutting real curve USDC reserve `-51.1%` to `13.31 USDC`, holders `5 -> 4`; details in [On-Chain Audit](On-Chain-Audit.md)).

---

## 8. `Transmission 001` & Post 5 Sweep — `2026-12-11 (11:38–11:46 UTC)` (`VERIFIED`)

Triggered by `@core.aeternum`'s debut **`REPRESENTATIVE TRANSMISSION•001`** optical Morse phrases (`CODENAME AZRAEL`, `THE LIGHT BRINGER SHALL BRING THE SPARK`) and Telegram Post 5 canonizing `core.aeternum`. Full structured data: [targeted_infra_and_handles_2026-12-11.json](../Evidence/OSINT-And-Radar/2026-12-11/targeted_infra_and_handles_2026-12-11.json) and [Dec 11 OSINT README](../Evidence/OSINT-And-Radar/2026-12-11/README.md).

- **Baseline `228` DNS / `80` RDAP (`11:39:01 UTC`):** **Unchanged** (`4 / 228` live pre-campaign false positives, `76 / 80` RDAP `404`; [infra_radar_2026-12-11.txt](../Evidence/OSINT-And-Radar/2026-12-11/infra_radar_2026-12-11.txt)). Only TLS delta: unrelated pre-campaign domain `codexaeternum.com` (`2025-02-13`, Hostinger) renewed its expired Let's Encrypt certificate on **`2026-12-10T19:16:26Z`** (valid through `2027-03-10`, SANs include `anamensis.uba.codexaeternum.com`).
- **NEW `Transmission 001` / Post 5 DNS (`156`) & RDAP (`65`):** `13` bases (`codenameazrael`, `codename-azrael`, `azraelcodename`, `lightbringeraeternum`, `aeternumlightbringer`, `thelightbringer`, `bringthespark`, `sparkaeternum`, `transmission001`, `transmission-001`, `representative001`, `aeternumtransmission`, `aeternumrepresentative`) × `12` TLDs (RDAP on `.com`/`.net`/`.org`/`.io`/`.xyz`) — **`62 / 65` RDAP `404`** and **`3 / 156` live, all pre-campaign false positives**: `thelightbringer.com` (`2012-06-25`), `thelightbringer.org` (`2026-02-23`), and `bringthespark.com` (`2013-04-24`).
- **Re-check `core` / `azrael` / `council` (`96` DNS / `8` RDAP):** Unchanged (`4 / 96` live pre-campaign false positives: `coreaeternum.com`/`.org`, `aeternumcore.com`/`.io`; `4 / 8` RDAP `404`). Combined Dec 11 coverage: **`480` DNS (`11` live, all pre-campaign)** and **`153` RDAP (`142 / 153` `404`)** — bringing cumulative unique coverage to **`564` domains** and **`220` RDAP (`209` `404`)** with **`0` campaign matches**.
- **Exact-domain CertSpotter CT (`10 / 10` `HTTP 200`, `0` `429`s):** **`0` issuances** across `9` candidate domains (`codenameazrael.com`, `codenameazrael.xyz`, `lightbringeraeternum.com`, `transmission001.com`, `aeternumtransmission.com`, `aeternumrepresentative.com`, `coreaeternum.com`, `coreaeternum.xyz`, `aeternumsecret.com`); **`6` issuances** on positive control **`coreaeternum.org`** (latest `not_before` `2026-10-31T00:35:49Z`, unchanged).
- **New passive handle probes (`16` Telegram + `10` TikTok — cumulative `184` [`171` unique] Telegram / `85` unique TikTok, `0` campaign matches):**
  - **Telegram (`16` probed):** `13 / 16` unregistered (`codenameazrael`, `codename_azrael`, `lightbringeraeternum`, `aeternumlightbringer`, `bringthespark`, `transmission_001`, `representative001`, `aeternumtransmission`, `aeternumrepresentative`, `aeternum_001`, `coreaeternum`, `core_aeternum`, `aeternumcore`); **`3` existing unrelated** — `@transmission001` (`2`-member group created `2023-11-23T18:13:44Z`, >3 yrs pre-campaign) plus `@azrael001` and `@thelightbringer` (personal accounts; display names/bios omitted per OPSEC policy).
  - **TikTok (`10` probed + typo check):** `9 / 10` not found (`statusCode: 10221`: `@codename.azrael`, `@codename_azrael`, `@lightbringer.aeternum`, `@thelightbringer.aeternum`, `@spark.aeternum`, `@representative.aeternum`, `@transmission.001`, `@transmission001`, `@aeternum.transmission`); **`1` pre-campaign unrelated**: `@codenameazrael` (created `2020-06-25T18:33:18Z`, `2` followers, `2` videos; >6 yrs pre-campaign; personal fields omitted). Separately confirmed `@core.aeternlum` returns `statusCode: 10221` (typo for `@core.aeternum`).
- **Multi-chain tokens:** **`0` new campaign tokens** across DexScreener (`7` targeted queries: `core.aeternum`, `codename azrael`, `codenameazrael` returned `0` pairs) and Solana Jupiter Lite API (`6` targeted + `3` companion queries returned `0` matches). Unofficial `ARCANA` (`EQZn...moon`) logged **`0` new transactions** since tx #8 (`8` lifetime, `4` holders, `13.308571 USDC` vault; DexScreener `[]` and Jupiter `usdPrice/liquidity=null` cleared after `>24 h` inactivity; formally disavowed by Telegram Post 4; see [On-Chain Audit](On-Chain-Audit.md)).

---

## Re-Running Future Sweeps

```powershell
# Fast baseline check (DNS + TLS + authoritative RDAP + DexScreener + paced Jupiter)
python tools\infra_radar.py

# Include crt.sh CT queries when healthy (note: dotless %keyword% raw=0 can false-negative;
# corroborate key exact domains directly via CertSpotter or dotted %.domain.tld)
python tools\infra_radar.py --crtsh
```

Recommended re-check dates: **Dec 14**, **Dec 15–20** (Representative window), and **Dec 30 – Jan 1**.
