# Evidence Drop — `@core.aeternum` Delta OSINT, Telegram & Infrastructure Radar (2026-12-07)

- **Captured (UTC):** `2026-12-07` `10:05–10:16 UTC`
- **Trigger Event:** `@arcana.aeternum` began following a fourth TikTok account, **`@core.aeternum` (`Core.Aeternum`)**, using the same solid gold pyramid + gold laurel-wreath emblem as `t.me/aeternumsecret` — departing from Dec 4 Telegram Post 2's statement that *"no fourth official page exists."*
- **Scope:**
  1. `t.me/aeternumsecret` public card + monotonic `?embed=1` scan (`id=1..45`) delta vs. `2026-12-06` `20:22–20:24 UTC` baseline (Post 4+ check, Post 2 edit check, subscriber/view/paid-Star deltas).
  2. Full baseline `python tools\infra_radar.py` re-run (`228` DNS / `80` RDAP) **+** targeted DNS (`60` core + `24` supplemental), authoritative RDAP (`25` core + `10` supplemental), TLS/HTTP inspection, exact-domain CertSpotter CT API (`9` domains), DexScreener, Solana Jupiter Lite API, and Solana mainnet RPC check of `EQZn...moon`.
  3. Passive Telegram handle scan (`25` unique handles across `core.aeternum` / `aeternumcouncil` variants) + search-index storefront/link-hub & directory sweep.
  4. Community OSINT delta: public Google Doc tracker re-export, Arctic Shift Reddit archive delta (`r/ArcanaAeternum` & `r/ARG`), and passive prior-identity provenance checks for `@core.aeternum` (`uid: 7704291364914086926`, created `2026-11-04T12:25:33Z`, renamed `2026-12-06T17:49:44Z`).
- **Collection Policy:** Strictly passive, read-only public OSINT — **zero** DMs, comments, signups, Discord joins, payments, or CAPTCHA/login-wall/rate-limit bypasses. Direct unauthenticated Reddit endpoints remain blocked (`HTTP 403` `new.json`, `HTTP 404` `.rss`); no bypass attempted. Arctic Shift API timeouts (`HTTP 422`) and parameter constraints (`HTTP 400`) were respected without aggressive retries.
- **Privacy / Redaction Check:** All committed files are plain UTF-8 text/JSON (`2.3–34.6 KB` across all `7` files; `2.3–32.2 KB` for the `6` sibling data files, pure LF line endings, `0` `\r` bytes, `0` media binaries). Zero personal emails, phone numbers, cookies, session tokens, signed CDN URLs, local host paths, or non-UTC timestamps. Reddit contributor handles on `r/ArcanaAeternum` are anonymized as `contrib_1`–`contrib_7` (`7` unique non-deleted authors; `contrib_1`–`contrib_4` match the prior Dec 6 audit). Personal Telegram display names, third-party `drive.google.com` URLs, private `t.me/+...` links, and third-party `discord.gg/` invite codes are redacted.
- **Uninvolved Creators & Pre-Existing Entities Note:** Pre-existing domain owners, unrelated Telegram channel operators, and third-party source creators (`aras4rt`, `Zack D. Films`) are documented neutrally and treated as uninvolved unless verified evidence shows otherwise.
- **Future-Dated Milestones (relative to `2026-12-07`):**
  - Disavowed `"10 December"` Initiation (`t.me/aeternumsecret` Post 3 warning) — **future-dated** (`2026-12-10`).
  - Announced `"official Representative of the Society"` window (`t.me/aeternumsecret` Post 3) — **future-dated** (`2026-12-15` to `2026-12-20`).
  - Main TikTok invitation countdown target (`January 1st, 6PM GMT`) — **future-dated** (`2027-01-01T18:00:00Z`).

---

## Executive Summary

| Check | Outcome (`2026-12-07 10:05–10:16 UTC`) | Status Tag |
| --- | --- | --- |
| **1. `t.me/aeternumsecret` Delta** | **No Post 4+** (`id=12..45` all `Post not found`, `0` errors; existing IDs remain `1, 9, 10, 11`). Display name, numeric ID (`5756838303`), bio, and gold pyramid + laurel-wreath emblem artwork unchanged. Post 2 (`id=10`) shows **no edit badge or timestamp change** in `?embed=1` *(caveat: body text is restricted to app view)*. Subscribers rose **`2,344` → `2,972`** (**`+628` / `+26.8%`** in `13.77 h`, ~`+45.6/hr`, `19.05×` vs. Dec 4 `156`). **Paid ⭐ Stars rose `99` → `113` (`+14` / `+14.1%`):** Post 1 `52→55` (`+3`), Post 2 `36→46` (`+10`), Post 3 `11→12` (`+1`). Post 3 views **`928` → `1.95K`** (`~+1,022`, `2.10×`). | `VERIFIED` |
| **2. Baseline + Targeted Domains & CT** | **Zero campaign-linked domains.** Original `228` DNS / `80` RDAP sweep unchanged (`4/228` live, `76/80` `404`). Targeted **`60`** core `core.aeternum` DNS (`5` bases × `12` TLDs): **`4` live & registered** (`21/25` core RDAP `404`), **all `4/4` pre-campaign false positives** (`coreaeternum.com` & `.org` created `2013-08-28`, `aeternumcore.com` `2025-08-04`, `aeternumcore.io` `2026-09-06` parked). Supplemental `24` `aeternumcouncil` / `aeternum-council` DNS: **`0/24` live** (`10/10` RDAP `404`). **CertSpotter CT (`9/9` `HTTP 200`, `0` rate limits):** `0` issuances on `8` domains; **`6` issuances** on positive control `coreaeternum.org` (`2026-10-30/31`). | `VERIFIED` |
| **3. Multi-Chain Token Radar & `EQZn...moon`** | **Zero `core.aeternum` / `coreaeternum` / `aeternumcouncil` tokens** on DexScreener or Solana Jupiter Lite API. **However, unofficial Nov 29 Moonshot ticker-squat `EQZn...moon` (`ARCANA`) recorded its 7th lifetime transaction** after `6d 23h` of dormancy: at **`2026-12-07T04:18:43Z`** (slot `478448806`), **1 holder fully exited `881,072.301416 ARCANA`** (`3.444554 USDC` net + `0.989999 USDC` fee = `4.434553 USDC` gross curve delta), dropping holders **`6` → `5`** and Jupiter liquidity **`$31.49` → `$27.04`**, causing DexScreener search to index the Meteora DBC bonding-curve pair. Remains an unofficial, tiny, unbonded ticker-squat. | `VERIFIED` |
| **4. Telegram Handles & Storefronts** | **`25` passive `t.me/<handle>` probes** (`9` core + `16` supplemental): **`22` unregistered, `3` existing, `0` errors, `0` campaign matches.** Existing `3`: `@aeternumcore_bot` (1-sub empty channel created `2026-05-20`), `@core_secret` (255-sub Russian nutrition channel created `2026-02-03`), and `@coresecret` (empty personal account, display name redacted). **Zero indexed storefronts/link hubs** (`whop.com`, `linktr.ee`, `carrd.co`, `gumroad.com`, `skool.com`, `beacons.ai`, `patreon.com`) or Telegram analytics listings (`tgstat`, `telemetr`, `combot`, `tlgrm`, `lyzem`). | `VERIFIED` |
| **5. Community Google Doc Tracker** | **Unchanged verbatim from Dec 4 baseline.** Plain-text export matches Dec 6 SHA-256 byte-for-byte (`5,758` B, `5,752` raw chars, `0`-char delta, `0` `core.aeternum` hits). HTML export differs by `+19` B solely from dynamic CSS class renumbering (`.c5` → `.c10`); stripped visible text identical; `0` `href`, `0` `img`, `0` comments. | `VERIFIED` |
| **6. Reddit Archive Delta (`r/ArcanaAeternum` & `r/ARG`)** | `r/ArcanaAeternum` grew **`7` → `8` posts** (`+1` new: `1yel9hd`, unofficial community Discord server by `contrib_7`, invite redacted) and **`13` → `30` archived comments** (`100%` coverage of `num_comments=30` across `contrib_1`–`contrib_7`): **`12` newly backfilled** historical comments on `1y8qq4n` (including **`19tmq5xd9bb1e` on `2026-12-04T20:24:46Z`** confirming a fake `"December 10th"` Telegram already existed on Dec 4!) + **`5` genuinely new comments** post-`2026-12-06T20:28Z` (including **`19tqf22ln6iyp` on `2026-12-06T22:04:15Z`** independently recovering the exact 5-row Spectrogram v2 text!). **Zero mentions of `@core.aeternum` or UID `7704291364914086926`.** Alleged TikTok DM comment (`19ton7bzvrurl`) remains text-only (`UNVERIFIED`). `r/ARG`: `12` comments since `2026-12-06T20:00Z` (through `2026-12-07T08:07:57Z`), `0` campaign hits; `1yd1od6` `num_comments` unchanged at `4`. | `VERIFIED` *(archive records)* / `CORROBORATED` *(Dec 4 fake Dec 10 TG lead)* / `UNVERIFIED` *(DM & YT leads)* |
| **7. `@core.aeternum` Prior-Handle Provenance** | **Prior TikTok handle not recovered passively.** `0` captures in Wayback CDX (`*7704291364914086926*`, `tiktok.com/@core.aeternum*`, `m.tiktok.com/h5/share/usr/7704291364914086926*`), `HTTP 404` (0 captures) in Common Crawl `CC-MAIN-2026-47` for `tiktok.com/@core.aeternum*` (`504` timeout on UID wildcard), `0` hits in Arctic Shift and `16` web searches (including `"The page is officially owned by the Aeternum now"`). Cannot distinguish aged-account acquisition, operator prior page, creator handoff, or rebranded `"knockoff white"` copycat from passive public archives alone. | `UNVERIFIED` *(prior identity)* / `VERIFIED` *(negative archive checks)* |

---

## Committed Files & SHA-256 Checksums

All files below live in `Evidence/2026-12-07_core-aeternum-osint/` (excluding `README.md` itself; `6` committed sibling data files, pure UTF-8 LF):

| File | Bytes | SHA-256 | Contents |
| --- | ---: | --- | --- |
| [google_doc_audit_2026-12-07.json](google_doc_audit_2026-12-07.json) | `2,276` | `91b67dc918ba0c9b9f9e527cd101befc2aabea592e7747f54822e422ace74e08` | Google Doc TXT/HTML re-export metadata, byte-for-byte TXT SHA-256 match vs. Dec 6, and HTML CSS diff note |
| [infra_radar_2026-12-07.txt](infra_radar_2026-12-07.txt) | `3,593` | `b393b6ae93bf6b6f4ca494d8db7ba149cd4a2d761521a8ceed6404b70e05d42b` | LF-normalized verbatim output of `python tools\infra_radar.py` (`2026-12-07 10:05:55Z`) |
| [reddit_and_provenance_audit_2026-12-07.json](reddit_and_provenance_audit_2026-12-07.json) | `32,181` | `f1b56b9633fab5cc98276650496724b832d461a3b671acaa28b685cd6721a1e2` | Anonymized `r/ArcanaAeternum` delta (`8` posts, `17` newly archived comments, `contrib_1`–`contrib_7`), keyword matrix, `r/ARG` delta, Wayback/Common Crawl CDX, and `16` web queries |
| [targeted_infra_core_2026-12-07.json](targeted_infra_core_2026-12-07.json) | `22,370` | `f3460ca47791b398829c0514932c1d5872b6c736a575d69fb8f59235cccfab49` | Targeted DNS (`60` + `24`), authoritative RDAP (`25` + `10`), TLS/HTTP metadata, CertSpotter CT (`9/9`), DexScreener/Jupiter queries, and `EQZn...moon` 7th Solana tx audit |
| [telegram_handle_scan_2026-12-07.json](telegram_handle_scan_2026-12-07.json) | `3,167` | `39cb453a780aac4dc338f60e5b5882aa6b208b6e3cab4763f4d097bb9920dd7c` | Sanitized inventory of `25` passive `t.me/<handle>` checks (`9` core + `16` supplemental; `3` unrelated existing, `22` unregistered, `0` errors) |
| [telegram_snapshot_2026-12-07.json](telegram_snapshot_2026-12-07.json) | `8,863` | `bb6becd361f78db80466278517b62c3a9219ae109eaff02fdaf5b630bcdf61f7` | Parsed `t.me/aeternumsecret` card, monotonic `?embed=1` scan (`1..45`), UTC timestamps, subscriber/view/reaction & paid-Star deltas vs. Dec 6 |

### Referenced Local Raw Captures (Gitignored under `ignored/swarm-core-osint/`)

`22` raw local downloads archived locally outside Git (`28` total SHA-256 digests recorded in this manifest: `6` committed + `22` raw):

| Local File | Bytes | SHA-256 | Notes |
| --- | ---: | --- | --- |
| `telegram_aeternumsecret_raw.html` | `11,678` | `bd1e02c3b7f9647c4207ee793e9ca484e9bac3aa565be62876910b9a5f92a2a2` | Public card HTML (`2026-12-07T10:08:12Z`, `2 972 subscribers`) |
| `telegram_avatar_raw.jpg` | `14,051` | `a101b2c0612ce3a3887ea5f79e1e4abe0e9a697ead5bb1cfecb93e48cf358163` | Downloaded public `og:image` JPEG for visual emblem check (uncommitted) |
| `tg_embed_1.html` | `14,415` | `9fee97b6c3e7a122236dd02bd4b3c68b87515e246facb3247b0c8649a89bd0ed` | `t.me/aeternumsecret/1?embed=1` (`2026-12-04T06:10:29Z`) |
| `tg_embed_9.html` | `15,235` | `94cfc3d0e354c2fe043d04f7ecf1164ecd96af14afda101b7040993dc11d105c` | `t.me/aeternumsecret/9?embed=1` (Post 1) |
| `tg_embed_10.html` | `15,244` | `ce4fc97e23b8cbe0eabe4a5368f92e91aeb69cfb4ac643cefe27424f323dfa02` | `t.me/aeternumsecret/10?embed=1` (Post 2; unchanged `15,244` B) |
| `tg_embed_11.html` | `15,243` | `0947842df3a23a4ecbb6fa49cdd27d95917129e56a50282df713b581eab888e9` | `t.me/aeternumsecret/11?embed=1` (Post 3) |
| `telegram_handles_unredacted.json` | `12,159` | `ebf0dfbba15b738e26e12a7b271177dbc17615054add0279825c0abb6cf70397` | Unredacted raw JSON for all `25` passive `t.me/<handle>` checks |
| `tg_handle_aeternumcore_bot.html` | `12,464` | `0baa51f806b4c150b4a4c1e4151925a16a7a03d11d08bc32ab326358e1a081c2` | Raw card confirming `@aeternumcore_bot` is a `1`-sub channel (`Preview channel`) |
| `infra_radar_raw.txt` | `3,644` | `1e8bb4cf7c322c86b1d9d0682c7357cf3c176f20fa74d45c81ae657348393807` | Raw CRLF redirected output (`51` B longer than LF file: `50` `\r` + `1` trailing `\n`) |
| `targeted_infra_raw.json` | `107,557` | `87ed85024f7507992cdc50aaf06189997515616826f5da4de495d039f186b0c3` | Raw DNS/RDAP/TLS/HTTP/CertSpotter/DexScreener/Jupiter capture |
| `dex_eqzn_raw.json` | `688` | `6b9989ce63386f9e2b9d4622a6cb46dd4c36811db0b3ee5f2da115baae9238cd` | DexScreener `/tokens/v1/solana/EQZn...moon` payload |
| `solana_eqzn_sigs.json` | `1,600` | `47b7dced96e2badde23e053bb069ad0b7072016c5d207d88df0138c92ed79c54` | Solana RPC `getSignaturesForAddress` (`7` lifetime signatures) |
| `solana_eqzn_tx7.json` | `14,205` | `4b2c6e964e95b9e393beae89b24cf883b5d335a8bde66667595f1d74b65dce8d` | Solana RPC `getTransaction` (`jsonParsed`) for 7th tx (`2026-12-07T04:18:43Z`) |
| `google_doc_raw.txt` | `5,758` | `22c55bf893480c091a424f1dcd2edb1235b0b05abbf7cff0a098c94a3ecda8d5` | UTF-8 with BOM (`EF BB BF`) + CRLF; exact SHA-256 match vs. Dec 6 |
| `google_doc_raw.html` | `19,435` | `27875bfc00a745df3194f75a35c8c5ed9fc3e3ea06a4be6d948ac6fe017d7115` | HTML export verifying `0` `href`, `0` `img`, `0` comments |
| `arctic_aet_posts.json` | `26,100` | `06d5a770ed56c9394a3b76921e7d9a171eff4a7fb51ee6872f3319a2d9d06ec4` | All `8` `r/ArcanaAeternum` posts |
| `arctic_aet_comments_retry.json` | `69,832` | `6a40a025e18cf0c46caf280528bd73c937910819272b5f117322df3dfdc4b895` | All `30` `r/ArcanaAeternum` comments (`100%` coverage) |
| `arctic_1yd1od6_post.json` | `18,683` | `3d3ff1afb22812078fc8832a836402c635ac236ef05712b1e7746ec4d5477357` | Direct `/api/posts/ids` metadata for `1yd1od6`, `1ycyyok`, `1yd1fa5`, `1yeds6s`, `1yedxam` |
| `as_rarg_cmts_since_dec6.json` | `27,955` | `4edf98e966c2955dee2e9eb67bd50ac27220f53a1d7e3c8e49287a213daa0587` | `12` `r/ARG` comments posted after `2026-12-06T20:00:00Z` |
| `as_r_arg_core_cmts.json` | `11` | `8fe32e407a1038ee38753b70e5374b3a46d6ae9d5f16cd5b73c53abaca8f5ed0` | Empty `{"data":[]}` result for `r/ARG` `body=core.aeternum` |
| `as_r_aet_uid_cmts.json` | `11` | `8fe32e407a1038ee38753b70e5374b3a46d6ae9d5f16cd5b73c53abaca8f5ed0` | Empty `{"data":[]}` result for `r/ArcanaAeternum` `body=7704291364914086926` |
| `extra_core_aet_phrase_cmts.json` | `11` | `8fe32e407a1038ee38753b70e5374b3a46d6ae9d5f16cd5b73c53abaca8f5ed0` | Empty `{"data":[]}` result for `r/ArcanaAeternum` `body=core` |

---

## 1. Telegram `t.me/aeternumsecret` Delta (`VERIFIED`)

Baseline reference: [2026-12-06_osint-and-radar](../2026-12-06_osint-and-radar/README.md) (`2026-12-06` `20:22:06Z` card / `20:24:20Z` embeds) and [2026-12-06_telegram-aeternumsecret](../2026-12-06_telegram-aeternumsecret/README.md) (`16:54–17:01Z`). Full parsed JSON: [telegram_snapshot_2026-12-07.json](telegram_snapshot_2026-12-07.json).

- **Web Preview & Channel Metadata (`2026-12-07T10:08:12Z`):**
  - `https://t.me/s/aeternumsecret` returned **`HTTP 302` → `https://t.me/aeternumsecret`** (content-protection / web-preview restriction remains enabled).
  - Display name (`Aeternum Secret`), numeric channel ID (`5756838303`), and full bio/description text are **100% unchanged verbatim** vs. `2026-12-06T20:22:06Z`.
  - Visual inspection of the downloaded `og:image` (`telegram_avatar_raw.jpg`, `14,051` B, served from `cdn5.telesco.pe`; rotating signed URL excluded) confirms the **same solid gold pyramid + symmetrical gold laurel-wreath emblem on black**.
- **Subscriber Growth:**
  - Dec 4 afternoon (`COMMUNITY-REPORTED`, Google Doc): `156`
  - `2026-12-06T17:01:00Z` (`VERIFIED`): `2,087`
  - `2026-12-06T20:22:06Z` (`VERIFIED`): `2,344`
  - `2026-12-07T10:08:12Z` (`VERIFIED`, raw card `"2 972 subscribers"`): **`2,972`**
    - vs. `2026-12-06T20:22:06Z` (`13.77 h` elapsed): **`+628` (`+26.8%`, `~+45.6 subs/hr`)**
    - vs. `2026-12-06T17:01:00Z` (`17.12 h` elapsed): **`+885` (`+42.4%`, `~+51.7 subs/hr`)**
    - vs. Dec 4 afternoon: **`19.05×`**

### Monotonic Message-ID Scan (`id=1..45` via `?embed=1`, `2026-12-07T10:08:13Z–10:08:45Z`)

| Msg ID | Role | Posted (UTC) | Views (`Dec 6 20:24Z`) | Views (`Dec 7 10:08Z`) | View Delta | Edited Badge? | Reactions (`Dec 7 10:08Z` vs. `Dec 6 20:24Z`) |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| `1` | `Channel created` service event | `2026-12-04T06:10:29Z` | — | — | — | No | — |
| `2–8` | Absent (`Post not found`) | *(pre-Post-1 setup)* | — | — | — | — | `7` prior sequential gaps unchanged |
| `9` | Visible **Post 1** (Purpose) | `2026-12-04T06:43:39Z` | `2.81K` | **`3.6K`** | `~+790` *(rounded)* | No | ⭐ **`55` (`+3`)**, 🔥 `145` (`+13`), ❤️ `66` (`+8`), 👍 `50` (`+10`), 🗿 `19` (`+3`) |
| `10` | Visible **Post 2** (3 Gates) | `2026-12-04T09:50:26Z` | `2.79K` | **`3.61K`** | `~+820` *(rounded)* | **No\*** | ⭐ **`46` (`+10`)**, 👍 `299` (`+21`), ❤️ `68` (`+6`), 🔥 `45` (`+4`), 🗿 `20` (`+2`) |
| `11` | Visible **Post 3** (`OFFICIAL NOTICE`) | `2026-12-06T16:15:49Z` | `928` | **`1.95K`** | **`~+1,022` (`+110.1%`, `2.10×`)** | No | ⭐ **`12` (`+1`)**, 👍 `219` (`+94`), ❤️ `47` (`+27`), 🔥 `11` (`+6`), 😐 `11` (`+7`) |
| `12–45` | **Absent (`Post not found`)** | — | — | — | — | — | **No Post 4+ published (`0` HTTP errors)** |

- **No Post 4+ Announcing `@core.aeternum`:** All `34` sequential IDs `12..45` return `Post not found`. As of `2026-12-07T10:08:45Z`, `@core.aeternum` has **not** been formally announced on `t.me/aeternumsecret`.
- **Paid Telegram ⭐ Star Surge (`99` → `113`, `+14` / `+14.1%`):** First verified increase since the Dec 6 baseline (`16:54Z` and `20:24Z` were both flat at `99`). Notably, `10` of the `14` new paid Stars went to Post 2 (`id=10`, the Dec 4 *"three gates"* post).
- **\*Post 2 (`id=10`) Edit-Check Caveat:** Public `?embed=1` meta HTML is byte-identical (`Dec 4 at 09:50`, `datetime="2026-12-04T09:50:26+00:00"`, no `edited` label/class, exact `15,244` B file size). However, because content protection hides the message body behind `"Please open Telegram to view this post"`, passive web embeds cannot rule out an in-app body edit if Telegram suppresses edit badges on restricted embeds.

---

## 2. Targeted Infrastructure, CT & Token Radar (`VERIFIED`)

Full structured data: [targeted_infra_core_2026-12-07.json](targeted_infra_core_2026-12-07.json). Full baseline re-run output: [infra_radar_2026-12-07.txt](infra_radar_2026-12-07.txt).

### A. Original `228`-Domain Baseline Re-Run (`2026-12-07 10:05:55Z`)

`python tools\infra_radar.py` matched the `2026-12-06 20:21:12Z` baseline across all **DNS** (`4 / 228` live: `aeternum-society.com`, `aeternumsociety.com`, `codexaeternum.com`, `codexaeternum.io`), **TLS** (`4` identical certs), and **RDAP** (`76 / 80` unregistered `404`). The only baseline delta was on Solana token **`EQZn...moon`** (see §2D below).

### B. Targeted `core.aeternum` & `aeternumcouncil` DNS / RDAP / TLS Sweep

- **Core scope (`5` bases × `12` TLDs = `60` DNS; × `5` TLDs = `25` authoritative RDAP):** `coreaeternum`, `core-aeternum`, `aeternumcore`, `aeternum-core`, `thecoreaeternum` across `.com`, `.xyz`, `.org`, `.net`, `.io`, `.gg`, `.co`, `.site`, `.app`, `.club`, `.shop`, `.vip` (RDAP on `.com`, `.net`, `.org`, `.io`, `.xyz`).
  - **DNS:** **`56 / 60` NXDOMAIN**; **`4 / 60` live**.
  - **RDAP:** **`21 / 25` unregistered (`HTTP 404`)**; **`4 / 25` registered** — **all `4 / 4` predate the late-November 2026 campaign** (`0` campaign matches).
- **Supplemental scope (`2` bases × `12` TLDs = `24` DNS; × `5` TLDs = `10` RDAP):** `aeternumcouncil`, `aeternum-council` (reflecting Dec 6 caption *"the council is formed"*).
  - **DNS:** **`0 / 24` live** (`100%` NXDOMAIN). **RDAP:** **`10 / 10` unregistered (`HTTP 404`)**.

| Domain | Resolved IP(s) | RDAP Created (UTC) | Last Changed (UTC) | Registrar | TLS `notBefore` (Issuer) | Passive HTTP & Assessment |
| --- | --- | --- | --- | --- | --- | --- |
| `coreaeternum.com` | `3.33.152.147`, `15.197.142.173` | `2013-08-28T20:25:58Z` | `2025-08-29T18:36:25Z` | GoDaddy.com, LLC | Apex `:443` timeout | **Unrelated (>13 yrs old)** — HTTP redirects to `https://www.coreaeternum.org/` |
| `coreaeternum.org` | `199.34.228.59` *(Weebly)* | `2013-08-28T20:25:48Z` | `2026-10-12T20:26:22Z` | GoDaddy.com, LLC | Apex `2026-10-31` / `www` `2026-10-30` *(Google Trust Services)* | **Unrelated (>13 yrs old)** — pre-existing interfaith/spiritual initiative (*"the eternal center"*) |
| `aeternumcore.com` | `13.248.169.48`, `76.223.54.146` | `2025-08-04T13:01:01Z` | `2026-09-13T14:22:26Z` | Dynadot Inc | Apex `UNRECOGNIZED_NAME` | **Unrelated (~16 mos old)** — Afternic/Sharknames parked domain (`114` B empty HTML) |
| `aeternumcore.io` | `162.255.119.90` | `2026-09-06T13:07:32Z` | `2026-09-11T13:08:16Z` | NameCheap, Inc. | Apex timeout; `www` `2026-11-14` *(Let's Encrypt)* | **Unrelated (~3 mos old; 77 d before `@arcana.aeternum`)** — standard Namecheap parking page at `https://www.aeternumcore.io/` |

### C. Exact-Domain CertSpotter Certificate Transparency (`9 / 9` `HTTP 200`, `0` Rate Limits)

Using exact-domain queries against `api.certspotter.com/v1/issuances` (`1.5 s` pacing; avoiding `crt.sh`'s verified dotless `%keyword%` false-negative defect):

| Domain | Scope | HTTP Status | Issuances | Latest `not_before` (UTC) | Notes |
| --- | --- | ---: | ---: | --- | --- |
| `coreaeternum.com` | Requested | `200` | `0` | — | Redirects over HTTP to `.org` |
| `coreaeternum.xyz` | Requested | `200` | `0` | — | Unregistered (`RDAP 404`) |
| `coreaeternum.org` | Requested *(positive control)* | `200` | **`6`** | `2026-10-31T00:35:49Z` | Google Trust Services (`2026-10-30/31`); confirms live CT detection |
| `coreaeternum.io` | Requested | `200` | `0` | — | Unregistered (`RDAP 404`) |
| `coreaeternum.net` | Requested | `200` | `0` | — | Unregistered (`RDAP 404`) |
| `core-aeternum.com` | Requested | `200` | `0` | — | Unregistered (`RDAP 404`) |
| `core-aeternum.xyz` | Requested | `200` | `0` | — | Unregistered (`RDAP 404`) |
| `aeternumcore.com` | Supplemental | `200` | `0` | — | Parked `2025-08-04` domain |
| `aeternum-core.com` | Supplemental | `200` | `0` | — | Unregistered (`RDAP 404`) |

### D. Multi-Chain Token Radar & `EQZn...moon` 7th Transaction Delta

- **Targeted DexScreener (`6` queries):** `0` pairs for `core.aeternum`, `coreaeternum`, and `aeternumcouncil`; `30` generic unrelated `core` keyword hits each for `core aeternum` and `aeternum core` (e.g., `WEIRDCORE`, `INVARA Core`, and an unrelated spam-keyword token — `0` campaign matches); **`1` pair** for `arcana.aeternum` (`EQZn...moon`).
- **Targeted Solana Jupiter Lite API (`7` queries, `2.5 s` pacing, `0` rate limits):** `0` matches for `core.aeternum`, `coreaeternum`, `core aeternum`, `aeternum core`, and `aeternumcouncil`; **`1` match** for `arcana.aeternum` & direct mint lookup (`EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon`).
- **On-Chain Movement on Unofficial `ARCANA` Ticker-Squat (`EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon`, baseline in [On-Chain-Audit.md](../../Case-File/On-Chain-Audit.md)):**
  - After **`6d 23h 02m 01s` of dormancy** (since tx #6 at `2026-11-30T05:16:42Z`), Solana mainnet recorded **lifetime tx #7** at **`2026-12-07T04:18:43Z`** (slot `478448806`, signature `3faLF2yTNVUwY3wrmzpwkt8mTC25jHPEqjLFMBaHBYXAmNdRBSx7AwTSr1gVFhTzVAT8CideETKddJmk2dSf7Kcc`, status `ok`, fee `62,232` lamports).
  - **What happened:** **1 existing holder executed a full exit**, selling **`881,072.301416 ARCANA`** (`0.0881%` of the 1B supply) back into the Meteora DBC bonding curve (`EMtgGErzCbYxBPedzmGG6KWEa4dG2SetzsrPxEtsveZi`, vault `993,738,637.881267` → `994,619,710.182683 ARCANA`) and closing their token account.
  - **USDC delta:** Curve USDC vault moved `31.661184` → `27.226631 USDC` (**`-4.434553 USDC`** gross curve outflow): seller received **`3.444554 USDC`** net and **`0.989999 USDC`** went to the protocol fee account.
  - **Aggregator impact:** Holders dropped **`6` → `5` (`-1`)**, Jupiter liquidity dropped **`$31.49` → `$27.04` (`-$4.45` / `-14.1%`)**, `stats24h` shows `numSells=1` / `sellVolume=$4.46`, and DexScreener newly indexed the bonding-curve pair (`fdv=$5,058.42`, `volume.h24=$4.45`, `0` buys / `1` sell). This represents a tiny retail exit, **not** an official launch or accumulation; the mint remains classified as an unofficial ticker-squat (no financial endorsement).

---

## 3. Telegram Handle Scan & Storefront Checks (`VERIFIED` negative)

Full inventory: [telegram_handle_scan_2026-12-07.json](telegram_handle_scan_2026-12-07.json).

- **Passive `t.me/<handle>` scan (`2026-12-07T10:08:45Z–10:09:04Z`, `25` unique handles, `0` errors):**
  - **Requested core (`9` handles):** `8` unregistered (`coreaeternum`, `core_aeternum`, `aeternumcore`, `aeternum_core`, `coreaeternum_bot`, `theaeternumcore`, `aeternumcouncil`, `aeternum_council`); **`1` existing unrelated**:
    - **`@aeternumcore_bot`** — despite the `_bot` suffix, public HTML serves a `Preview channel` link and `1 subscriber` count (`entity_type: channel`), empty description, `/1?embed=1` created **`2026-05-20T07:10:59Z`** (6+ months before late-Nov 2026 campaign; `0` campaign indicators).
  - **Supplemental adjacent (`16` handles):** `14` unregistered (`thecoreaeternum`, `coreaeternumofficial`, `core_aeternum_official`, `core_aeternum_bot`, `aeternum_core_bot`, `aeternumcouncil_bot`, `aeternum_council_bot`, `councilaeternum`, `council_aeternum`, `theaeternumcouncil`, `aeternumsecret_bot`, `aeternumcoreofficial`, `aeternumrepresentative`, `aeternum_representative`); **`2` existing unrelated**:
    - **`@core_secret`** — unrelated Russian-language nutrition/dietitian channel (`255 subscribers`), created **`2026-02-03T06:54:39Z`** (~10 months pre-campaign).
    - **`@coresecret`** — empty-description personal Telegram account (`display_name` redacted per privacy rules; `0` campaign indicators).
- **Storefronts, Link Hubs & Telegram Directories (web index, `2026-12-07T10:05–10:08Z`):**
  - **Zero** indexed pages matching `core.aeternum`, `coreaeternum`, `aeternumsecret`, or `aeternumcouncil` on `whop.com`, `linktr.ee`, `carrd.co`, `gumroad.com`, `skool.com`, `beacons.ai`, or `patreon.com`.
  - **Zero** indexed entries for `aeternumsecret` on `tgstat.com`, `telemetr.io`, `combot.org`, `tlgrm.eu`, or `lyzem.com`.

---

## 4. Community OSINT Delta (`2026-12-07`)

### A. Public Community Tracker Google Doc (`VERIFIED` unchanged)

Full metadata: [google_doc_audit_2026-12-07.json](google_doc_audit_2026-12-07.json).

- **TXT export (`2026-12-07T10:10:53Z`, `HTTP 200`):** `5,758` bytes, UTF-8 with BOM + CRLF, `5,752` raw chars (`5,677` LF-normalized without BOM), `75` lines, **SHA-256 `22c55bf893480c091a424f1dcd2edb1235b0b05abbf7cff0a098c94a3ecda8d5` — exact byte-for-byte match vs. Dec 6 (`0`-char delta)**. Title remains `"... (as of Dec 4)"`; `0` mentions of `core.aeternum`.
- **HTML export (`2026-12-07T10:10:54Z`, `HTTP 200`):** `19,435` bytes (`+19` B vs. Dec 6's `19,416` B) solely due to Google Docs server-side dynamic CSS class renumbering (e.g., `.c5` → `.c10`). Visible stripped text is identical; **`0` hyperlinks (`href`), `0` images (`<img>`), `0` comment anchors (`cmnt`)**.

### B. Arctic Shift Reddit Archive Delta (`r/ArcanaAeternum` & `r/ARG`)

Full anonymized audit: [reddit_and_provenance_audit_2026-12-07.json](reddit_and_provenance_audit_2026-12-07.json). Direct Reddit remained blocked (`HTTP 403` `new.json`, `HTTP 404` `.rss`, checked `2026-12-07T10:10:54Z`; zero bypass).

- **`r/ArcanaAeternum` Totals (`100%` Comment Coverage):**
  - Posts: `7` → **`8`** (**`+1` new post** since `2026-12-06T20:28Z`).
  - Comments: `13` → **`30`** (**`+17` newly archived comments**, matching `sum(num_comments) = 30` across all `8` posts!). All `13` prior comments remain intact with `0` edits or deletions.
  - Unique contributors: **`7`** (`contrib_1`–`contrib_7`; `contrib_1`–`contrib_4` keep identical assignments from Dec 6; total `38` items = `2 + 13 + 5 + 10 + 1 + 4 + 3`).
  - Freshness: latest post `2026-12-06T21:28:57Z` (`retrieved_on` `21:29:07Z`); latest comment `2026-12-06T22:18:47Z` (`retrieved_on` `22:22:26Z`). *(Separately, `r/ARG` comment ingestion is verified active through `2026-12-07T09:19:37Z`.)*
- **Key Findings Among the `+1` Post & `+17` Newly Archived Comments:**
  1. **Earlier Dec 4 Corroboration of Fake `"December 10th"` Telegram (`VERIFIED` comment / `CORROBORATED` claim):** Arctic Shift backfilled `12` historical comments (`2026-12-02`–`2026-12-04`, `retrieved_on` `2026-12-06T21:59:55Z`) on thread `1y8qq4n`. In **`cmt:19tmq5xd9bb1e` (`2026-12-04T20:24:46Z`, `contrib_6`)**, the user writes:
     > *"I have been led to two telegrams off of this, one fake with a December 10th date an a new one seemingly created after the fake one gained a few followers. There is also a commenter saying they found a YouTube video associated with all this but that has returned no results."*
     - This moves the earliest documented public report of a `"December 10th"` fake Telegram **back to `2026-12-04`** (two days before `t.me/aeternumsecret` Post 3 warned against it on `2026-12-06T16:15:49Z`), corroborating the independent Dec 6 TikTok comments in [2026-12-06_gates-and-transmissions](../2026-12-06_gates-and-transmissions/README.md).
  2. **Independent Community Recovery of Spectrogram v2 (`VERIFIED`):** On thread `1yedxam`, `contrib_2` posted **`cmt:19tqf22ln6iyp` (`2026-12-06T22:04:15Z`)** transcribing the full 5-row spectrogram verbatim — matching [2026-12-06_spectrogram-v2-highrate](../2026-12-06_spectrogram-v2-highrate/README.md) character-for-character (`CURIOSITY LED YOU / BENEATH THE SURFACE. / STRANGE HOW IT / VANISHES WHEN THE / SUBJECT IS AUTHORITY.`).
  3. **Unofficial Community Discord Server (`VERIFIED` Reddit record):** New contributor `contrib_7` posted an unofficial community Discord invitation in `cmt:19tqdffqyep37` (`21:27:44Z`, on `1yedxam`), `cmt:19tqdfsmub5gl` (`21:27:57Z`, on `1yd01ql`), and standalone **`post:1yel9hd` (`21:28:57Z`)**. The invite code is redacted (`[redacted third-party Discord invite]`) and the server was **not** joined per passive OSINT policy.
  4. **Unchanged / Negative Leads:**
     - **`@core.aeternum` / `coreaeternum` / `7704291364914086926` / `"owned by the Aeternum"`:** **`0` hits**.
     - **Missing `7A-15` & `7A-16`:** **`0` literal hits** (backfilled `1y8qq4n` comments `19tmsyj2awfq8`, `19tmvm8peddwk`, `19tmvszyz4qeb` by `contrib_4` & `contrib_2` note checking the two smaller TikTok pages for `"15 or 16"` without finding them; `19tmqt2jikcdd` logs `7A-17` with `https://i.redd.it/685tj6g6tl5i1.png`).
     - **Alleged TikTok DM Reply (`cmt:19ton7bzvrurl`):** Unchanged, text-only, no screenshot attached — underlying DM remains **`UNVERIFIED`**.
     - **Alleged YouTube Video (`cmt:19tms1bbvgo81`, `2026-12-04T21:06:44Z`, `contrib_6`):** References an inline image (`https://i.redd.it/wxeqrvz7yl5i1.jpeg`) about an unlocated YouTube video claim — **`UNVERIFIED`**.
- **`r/ARG` Delta & API Limits:**
  - `12` `r/ARG` comments retrieved after `2026-12-06T20:00:00Z` (`2026-12-06T21:52:26Z` – `2026-12-07T08:07:57Z`, `max retrieved_on 2026-12-07T09:19:37Z`): **`0` campaign hits**.
  - `r/ARG` post `1yd1od6` checked via `/api/posts/ids`: `num_comments` remains **`4`** (unchanged vs. Dec 6).
  - Transparent limitation: global unscoped Arctic Shift searches return `HTTP 400` (subreddit or author required), and several broader queries (`1yd1od6` comment retry, `r/ARG` recent posts retry, `r/InternetMysteries`, `r/codes`, `r/mystery`, `r/RBI`, `r/TikTok`) returned `HTTP 422` (*"Timeout. Maybe slow down a bit"*). One `6 s`-paced sequential retry pass was executed and then stopped cleanly.

---

## 5. `@core.aeternum` Prior-Identity Provenance & False-Positive Disambiguation

Cross-referencing the companion `@core.aeternum` TikTok profile audit (`Evidence/2026-12-07_core-aeternum`): numeric UID **`7704291364914086926`** (`createTime` `2026-11-04T12:25:33Z` — `18` days older than `@arcana.aeternum`), renamed **`2026-12-06T17:49:20Z`** (nickname) / **`17:49:44Z`** (handle), `32,380` followers, `62,903` likes (`~1.94` likes/follower), `0` public videos, bio `"The page is officially owned by the Aeternum now."`

- **Archive & Index Checks (`VERIFIED` negative within checked scope):**
  - **Wayback Machine CDX API (`2026-12-07T10:09–10:11Z`):** `HTTP 200`, **`0` captured rows** for `*7704291364914086926*`, `m.tiktok.com/h5/share/usr/7704291364914086926*`, `tiktok.com/@core.aeternum*`, `t.me/aeternumsecret*`, and `reddit.com/r/ArcanaAeternum/*`.
  - **Common Crawl CDX (`CC-MAIN-2026-47`, November 2026 Index, checked `2026-12-07T10:15:45Z`):** `tiktok.com/@core.aeternum*` → **`HTTP 404`** (`0` captures); `*7704291364914086926*` → `HTTP 504 Gateway Time-out` (infix wildcard timeout).
  - **Web Search (`16` queries, `2026-12-07T10:05–10:15Z`):** **`0` campaign matches** for `"7704291364914086926"` (incl. third-party TikTok tracker sites), `"core.aeternum" site:tiktok.com`, `"The page is officially owned by the Aeternum now"`, `"officially owned by the Aeternum"`, or `"knockoff white" / "white envelope"` + `"December 10"`.
- **Prior-Identity Verdict (`UNVERIFIED`):** The handle held by UID `7704291364914086926` prior to `2026-12-06T17:49:44Z` is **not recoverable from the passive public archives checked**. While creation date, follower/like counts with wiped videos, and the `"officially owned by the Aeternum now"` bio indicate a renamed pre-existing TikTok account, current public evidence **cannot** determine whether it was (a) a purchased/acquired aged account, (b) an operator's prior page, (c) a willing creator handoff, or (d) the former `"10 December"` / `"knockoff white"` copycat page.
- **Disambiguated False Positives Filtered Out:**
  - *Aeternum* malware loader / blockchain C2 threat-intel reports (`alienvault.com`, `daily.dev`)
  - *Stellaris: Gigastructural Engineering* mod (*"The Aeternum"* empire at the galactic core)
  - *Aeternum IT Solutions* (*"Core Aeternum"* / Aeternum Constitutional AI architecture)
  - `coreaeternum.org` / `coreaeternum.com` (registered `2013-08-28`, interfaith/spiritual initiative)
  - Amazon Games *New World: Aeternum* (unrelated RPG; servers scheduled to shut down `2027-01-31`)
  - *Aeternum Game Studios* (*Aeterna Noctis* / *Summum Aeterna* / *Aeterna Lucis*) and *Stoneworks MC* (*Civium Aeternum*)
