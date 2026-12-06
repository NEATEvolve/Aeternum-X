# Evidence Drop — Community OSINT, Telegram Delta & Infrastructure Radar (2026-12-06)

- **Captured (UTC):** `2026-12-06` `20:21–20:34 UTC`
- **Scope:** Re-export of public community tracker Google Doc; primary-source verification of alleged TikTok DM reply; search for the disavowed `"10 December"` Initiation claim; search for missing `[TRANSMISSION // 7A-15]` / `[TRANSMISSION // 7A-16]`; `t.me/aeternumsecret` growth & message-ID continuity delta vs. the `16:54–17:01 UTC` baseline; and fresh `python tools\infra_radar.py --crtsh` + supplemental Certificate Transparency (CT) run.
- **Collection Policy:** Strictly passive, read-only public OSINT — **zero** DMs, comments, signups, payments, or CAPTCHA/login-wall/403 bypasses. Direct unauthenticated Reddit JSON returned `HTTP 403 Blocked` (`new.json`) and `HTTP 404 Not Found` (`.rss`); no bypass was attempted. Community threads were audited using public search indexes and the documented third-party public archive API **Arctic Shift** (`arctic-shift.photon-reddit.com`).
- **Privacy / Redaction Check:** All committed files are plain UTF-8 text/JSON (`2–19 KB`, LF line endings, no images/video/audio). Zero personal emails, phone numbers, session cookies, local filesystem paths, or local-clock timestamps. Individual Reddit contributor handles are anonymized as `contrib_1`–`contrib_4`; personal Telegram display names, signed widget tokens, and private `t.me/+...` invite links are excluded. Full text of the third-party community Google Doc is kept only in gitignored `ignored/swarm-osint/` rather than republished verbatim.
- **Uninvolved Creators Note:** Third-party creators referenced in community links (`aras4rt`, `Zack D. Films`) are treated neutrally as uninvolved source creators unless verified evidence proves otherwise.
- **Future-Dated Milestones (relative to `2026-12-06`):**
  - Disavowed `"10 December"` Initiation (`t.me/aeternumsecret` Post 3 warning) — **future-dated** (`2026-12-10`).
  - Announced `"official Representative of the Society"` window (`t.me/aeternumsecret` Post 3) — **future-dated** (`2026-12-15` to `2026-12-20`).
  - Main TikTok invitation countdown target (`January 1st, 6PM GMT`) — **future-dated** (`2027-01-01T18:00:00Z`).

---

## Executive Summary

| Task | Outcome | Status Tag |
| --- | --- | --- |
| **1. Community Google Doc Tracker** | Unchanged from `"as of Dec 4"` baseline (`5,752` raw UTF-8 chars incl. BOM & CRLF, `0`-char delta; `0` hyperlinks, `0` images, `0` comments in HTML export). Zero Dec 5–6 additions. | `VERIFIED` |
| **2. Alleged TikTok DM Reply** | Exact primary Reddit comment located (`t1_19ton7bzvrurl`, `2026-12-05T22:12:38Z`, `r/ArcanaAeternum` thread `1yd1fa5`, 4-line text quote by same author `contrib_2` who posted the Google Doc). **Text-only — no screenshot/image attached** (even though `contrib_2` attached an inline image `88 s` earlier). Comment existence is `VERIFIED`; the **underlying alleged TikTok DM reply remains `UNVERIFIED`**. | `VERIFIED` *(comment exists)* / **`UNVERIFIED`** *(alleged DM itself)* |
| **3. Disavowed `"10 December"` Claim** | Zero verified URLs or handles found across `r/ArcanaAeternum`, recent `r/ARG`, `119` passive `t.me/<handle>` probes (`0` campaign matches; `22` existing are unrelated/pre-campaign), public web indexes, or YouTube searches. Unrelated false positives filtered out. Separate TikTok comment leads ([`2026-12-06_gates-and-transmissions`](../2026-12-06_gates-and-transmissions/README.md)) report a `"knockoff white"` envelope page with a `"December 10th"` date (no time) and a QR to a ~`400`-member Telegram group (no `@handle` identified yet). | `VERIFIED` *(negative scan scope)* / `COMMUNITY-REPORTED` *(TikTok comment descriptions)* |
| **4. Missing `7A-15` & `7A-16`** | **Not found** across all `7` archived `r/ArcanaAeternum` posts, `13` comments, `r/ARG` `1yd1od6`, Google Doc tracker (only noted as missing), Wayback CDX (`0` captures), or web indexes. | `VERIFIED` *(absent in audited archives)* |
| **5. `t.me/aeternumsecret` Delta** | Subscribers rose from **`2,087`** (`17:01Z`) to **`2,344`** (`20:22Z`, **`+257` / `+12.3%`**, ~`+76.7/hr`, `15.03×` vs. `156` on Dec 4). **No Post 4+** (`id=12..45` all `Post not found`). Exact monotonic message IDs via `?embed=1`: `id=1` created **`2026-12-04T06:10:29Z`**; `id=2..8` absent (`7` pre-Post-1 gaps during 33-min setup); **`id=9, 10, 11` strictly consecutive** (proving zero deleted posts or service events between Post 1, Post 2, and Post 3). Paid ⭐ Stars unchanged at **`99`**. | `VERIFIED` |
| **6. `infra_radar.py --crtsh` + CT** | DNS (`4/228` live, all pre-existing 2024–2025 false positives), RDAP (`76/80` unregistered `404`), DexScreener, and Jupiter (`1` dormant Nov 29 Moonshot mint `EQZn...moon`, `6` holders) unchanged. `crt.sh` returned `HTTP 200 raw=0` on `3/7` patterns and `502`/timeout on `4/7` — **important caveat discovered:** `crt.sh` `%keyword%` without dots produced a false-negative `0` on `%aeternumsociety%` while exact `aeternumsociety.com` returned `80` rows. Secondary **CertSpotter CT API** confirmed `0` issuances on `9` core campaign domains (`12` on positive control `aeternumsociety.com`) before hitting `HTTP 429`. | `VERIFIED` |

---

## Committed Files & SHA-256 Checksums

All files below live in `Evidence/2026-12-06_osint-and-radar/` (excluding `README.md` itself):

| File | Bytes | SHA-256 | Contents |
| --- | ---: | --- | --- |
| [ct_supplemental_2026-12-06.txt](ct_supplemental_2026-12-06.txt) | `2,122` | `e931aaca159fc8a64bfc2ee223beed32230f1a16e5da72d6d9bfc9d4f0b1f1e2` | Paced `crt.sh` 45 s retry, positive control (`aeternumsociety.com`), and CertSpotter public CT API checks |
| [google_doc_audit.json](google_doc_audit.json) | `2,913` | `89e0eb7834f4ec27b29dba18eec0ed9fbd97ceac3c13643feb717e9f211d60fb` | Structured metadata, raw hashes, headings, keyword counts, and Dec 4 baseline diff for the public Google Doc |
| [infra_radar_2026-12-06.txt](infra_radar_2026-12-06.txt) | `3,861` | `12b9446282513dc4a66e6c18cddd7ea78a97bbbcf11c1bb5e5e65f4ac155e54b` | LF-normalized verbatim output of `python tools\infra_radar.py --crtsh` (`2026-12-06 20:21:12Z`) |
| [reddit_archive_audit_2026-12-06.json](reddit_archive_audit_2026-12-06.json) | `19,357` | `1f466034f114b8cd5bcc89ebb1325e63d89014f66dd6b8e62d13200ea29f3201` | Anonymized audit of all archived `r/ArcanaAeternum` posts (`7`) & comments (`13`), `r/ARG` matches (`2`), keyword matrix, Wayback CDX `0`-row check, and extra YouTube search results |
| [telegram_copycat_scan_2026-12-06.json](telegram_copycat_scan_2026-12-06.json) | `10,875` | `e8e7a2257aaacc7155b4f8b10c54db9ad1313c41731f5b671d5143b2e176ae9e` | Sanitized inventory of `119` unique passive `t.me/<handle>` checks (`22` existing unrelated, `97` unregistered, `0` errors) |
| [telegram_snapshot_2026-12-06.json](telegram_snapshot_2026-12-06.json) | `7,337` | `5b35afbe1a4d00e75b8c6e960c8d68700e85898d8fdcdd81071014f7d4efa8a5` | Parsed `t.me/aeternumsecret` card, monotonic `?embed=1` scan (`1..45`), exact UTC timestamps, view/reaction deltas vs. `16:54–17:01Z` |

### Referenced Local Raw Captures (Gitignored under `ignored/swarm-osint/`)

| Local File | Bytes | SHA-256 | Notes |
| --- | ---: | --- | --- |
| `google_doc_raw.txt` | `5,758` | `22c55bf893480c091a424f1dcd2edb1235b0b05abbf7cff0a098c94a3ecda8d5` | UTF-8 with BOM (`EF BB BF`) + CRLF; `5,752` raw chars |
| `google_doc_raw.html` | `19,416` | `baad00e7709c3ed340baed16bf5ab86602ef8690bf4b66b39d4e05cfb5497c7f` | HTML export verifying `0` `href`, `0` `img`, `0` comments |
| `telegram_aeternumsecret_raw.html` | `11,680` | `91450ef13af3a5e70d7ee4adcb8217853dde0e74f2eeeec72cb05f6a1f2a8507` | Final URL `https://t.me/aeternumsecret` after `302` from `/s/` |
| `tg_embed_1.html` | `14,416` | `4685c0793ec28051dc9d4ca5d66ccb8bb45814a6d17b7f4d6b3ca3fb542f08eb` | `t.me/aeternumsecret/1?embed=1` (`2026-12-04T06:10:29Z`) |
| `tg_embed_9.html` | `15,236` | `725dbbe9e8cf221bf350040ba09ef82080137ea9679e33e98874d0011c47afba` | `t.me/aeternumsecret/9?embed=1` (Post 1) |
| `tg_embed_10.html` | `15,244` | `d6a56ca12963a514fd267434dc3cecf82bf3c3f3b4cac8f2fbd803fb7424e69d` | `t.me/aeternumsecret/10?embed=1` (Post 2) |
| `tg_embed_11.html` | `15,240` | `3ff6d987b675c41933e8e68552d821f163099c5194b5c02841f805685d3df956` | `t.me/aeternumsecret/11?embed=1` (Post 3) |
| `infra_radar_raw.txt` | `3,920` | `3696a2ec766f3c85fdcb675125759798bf23cdfdbc81c84b71f5dba5eaab4f59` | Raw CRLF `Tee-Object` output (`59` bytes longer than LF `infra_radar_2026-12-06.txt`: `58` `\r` bytes + `1` trailing blank `\n`) |
| `arctic_sub_search_aet.json` | `23,539` | `3be08dc814eac0e5db576784890125bc8232d8de0a6e3b8bef9c30bca7b3a716` | All `7` `r/ArcanaAeternum` posts |
| `arctic_all_aet_cmts.json` | `31,248` | `ae769532dad5bb5cbaa7774b9783428058d9974aa3769e1ff2a527cc1143341b` | All `13` `r/ArcanaAeternum` comments |
| `arctic_posts_ids.json` | `15,450` | `666aaea12127f9c49dfa0d8ffe9373357cc117e2c0860d3efab06fb0899900ab` | Direct lookup for `1yd1fa5`, `1yd01ql`, `1y8qq4n`, `1yd1od6` |
| `arctic_comments_1yd1od6.json` | `7,585` | `9deadc062ac67603de79b25adb20537674dcf02102f8cfacc2ff3fe1b4ae51a2` | `3` archived comments on `r/ARG` `1yd1od6` |
| `arctic_rarg_recent.json` | `89,698` | `b8bebe3a156eb56edbffd0059116cf4d4aa5f75090945076cb36fe5edde560d0` | `25` most recent `r/ARG` posts |

---

## 1. Community Tracker Google Doc Re-Export (`VERIFIED`)

- **Export URLs:**
  - `https://docs.google.com/document/d/1bPOiOtBF1lrZr5570UOKRvy3fn6n8svYB46zPEFbK44/export?format=txt` (`HTTP 200`, `2026-12-06T20:22:05Z`)
  - `https://docs.google.com/document/d/1bPOiOtBF1lrZr5570UOKRvy3fn6n8svYB46zPEFbK44/export?format=html` (`HTTP 200`, `2026-12-06T20:23:11Z`)
- **Size & Diff vs. Baseline:**
  - Prior baseline in `Case-File/Investigation-Log.md`: `"as of Dec 4"`, `5,752` chars.
  - Current export: `5,758` bytes (UTF-8 with 3-byte BOM + CRLF), **`5,752` raw characters** (`5,751` without BOM, `5,677` LF-normalized, `75` lines) -> **`0`-character delta**.
  - Line 1 title remains: `Arcana Aeternum / "Accept or Regret" TikTok mystery: what we know so far (as of Dec 4)`.
  - HTML export confirms **`0` external hyperlinks (`href`)**, **`0` embedded images (`<img>`)**, and **`0` Google Docs comment anchors (`id="cmnt..."`)**.
- **New Dec 5–6 Content:** **None.** Zero mentions of Dec 5/6 uploads, `"We Hear You."`, `"HEAR THE WIND."`, spectrograms, `aras4rt` / *"Secrets of Giza"*, the alleged DM reply, `"10 December"`, the `"Representative"` window, `"white envelope"`, or copycat handles. No direct TikTok URLs appear anywhere in the document.
- *(See [google_doc_audit.json](google_doc_audit.json) for full section inventory and keyword hit counts.)*

---

## 2. Verification of Alleged Creator TikTok DM Reply

- **Direct Reddit access (`VERIFIED` block):**
  - `https://www.reddit.com/r/ArcanaAeternum/new.json?limit=25` -> `HTTP 403 Blocked` (`2026-12-06T20:22:07Z`)
  - `https://www.reddit.com/r/ArcanaAeternum/.rss` -> `HTTP 404 Not Found` (`2026-12-06T20:22:07Z`)
  - Wayback Machine CDX API (`2026-12-06T20:25:35Z`) -> `0` captured rows for `r/ArcanaAeternum`, `r/ARG/comments/1yd1od6`, `t.me/aeternumsecret`, the Google Doc, and `@arcana.aeternum`.
- **Primary source located via public Arctic Shift archive (`VERIFIED` comment record):**
  - **Thread:** `https://www.reddit.com/r/ArcanaAeternum/comments/1yd1fa5/i_keep_trying_to_post_but_reddit_filters_keep/`
  - **Comment ID / URL:** `t1_19ton7bzvrurl` — `https://www.reddit.com/r/ArcanaAeternum/comments/1yd1fa5/i_keep_trying_to_post_but_reddit_filters_keep/19ton7bzvrurl/`
  - **Posted (UTC):** `2026-12-05T22:12:38Z` (`edited: false`, `has_media_metadata: false`, author: `contrib_2`, same anonymized contributor who created the Dec 4 Google Doc tracker threads `1yd1fa5` and `1yd1od6`).
  - **Exact archived text (4-line quoted stanza using curly quotes and Markdown double-space line breaks):**
    > I messaged the arcana account on TikTok and they responded!
    >
    > “For what you see is the veil.  
    > What lies beneath is the trail.  
    > The obvious is the noise.  
    > What remains hidden is the choice.”
- **Evidentiary Verdict — Underlying DM Claim Remains `UNVERIFIED`:**
  - The comment contains **no screenshot, no screen recording, no image URL, no TikTok sender handle, and no message timestamp**.
  - Notably, the exact same contributor (`contrib_2`) **successfully uploaded an inline image** (`https://i.redd.it/qmn5qldmet5i1.jpeg`) in comment `19ton4z1j3ds2` (`2026-12-05T22:11:10Z`) — **88 seconds earlier** inside the same thread — demonstrating image attachment worked on the subreddit.
  - Web searches on X/Twitter, Reddit indexes, and trackers turned up **zero** independent corroborating screenshots or second witnesses. Per `How-The-Investigation-Works.md`, an unarchived text-only DM report stays strictly **`UNVERIFIED`**.

### Related Community Media URLs Recovered from `r/ArcanaAeternum` (`VERIFIED` archive links)

- **Cross-referenced in [`2026-12-06_asset-provenance`](../2026-12-06_asset-provenance/README.md):**
  - Post `1yd01ql` (`2026-12-04T21:32:51Z`, *"Latest image"*, citing `aras4rt` / *"Secrets of Giza"*): `https://i.redd.it/8r3amoiv2m5i1.png`
  - Comment `19tmw6rw5euec` (`2026-12-04T22:39:49Z`, second Highlight QR image): `https://i.redd.it/xt0ixektem5i1.png`
- **Cross-referenced in [`2026-12-06_spectrogram-v2-highrate`](../2026-12-06_spectrogram-v2-highrate/README.md):**
  - Dec 6 post `1yeds6s` (`2026-12-06T16:16:08Z`, *"Latest Spectrogram"*): `https://i.redd.it/py6xt547sy5i1.png`
  - Dec 6 post `1yedxam` (`2026-12-06T16:22:04Z`, *"2nd Spectrogram"*): `https://i.redd.it/yx54lfb9ty5i1.png` + `[redacted third-party Google Drive link]`
  - Dec 5 spectrogram comment uploads on `1yd1fa5`: `https://i.redd.it/2w02on8ibt5i1.jpeg` (`21:53:40Z`), `https://i.redd.it/qmn5qldmet5i1.jpeg` (`22:11:10Z`)

*(Note: Arctic Shift freshness for `r/ArcanaAeternum` spans creation `2026-11-29T21:59:29Z` through post `1yedxam` at `2026-12-06T16:22:04Z` and comment `19tq2bkhqmef9` at `2026-12-06T17:18:42Z`, latest `retrieved_on` `2026-12-06T18:55:36Z`. On `r/ARG` `1yd1od6`, `num_comments=4` while `3` comments are archived — `1` comment likely removed/AutoMod or unindexed.)*

---

## 3. Search for Disavowed `"10 December"` Initiation Claim

- **Reddit archive check (`VERIFIED` negative):** `0` hits for `10 December` / `December 10` / `Dec 10` / `white envelope` / `copycat` / `knockoff` / `fake` / `fraud` across all `7` `r/ArcanaAeternum` posts, `13` comments, `r/ARG` `1yd1od6` (`3` archived comments), and `25` most recent `r/ARG` posts.
- **Public Telegram handle probe (`VERIFIED` negative across `119` handles):**
  - Passively probed **`119` unique candidate `t.me/<handle>` slugs** spanning core variants (`aeternumsecrets`, `aeternum_secret`, `aeternumchannel`, `arcanaaeternum`, `initiumaeternum`, `aeternuminitiation`, etc.), white-envelope / non-`.aeternum` Latin prefixes (`albaaeternum`, `luxaeternum`, `ordoaeternum`, `veritasaeternum`, `lumenaeternum`, `whiteenvelope`, etc.), and Dec 10 strings (`december10`, `dec10th`, `10december`, `dec10initiation`, `aeternum10`, etc.).
  - Result: **`97` unregistered**, **`0` errors**, **`22` existing** — **`0` campaign or Dec 10 matches**:
    - All **`15 / 15`** existing channels (`10`) and groups (`5`) have verified `/1?embed=1` creation timestamps **predating late November 2026** (`2021-01-11` through `2026-11-05`), e.g. `@codexaeternum` (`2025-06-17`, 5-member alchemy circle), `@aeternum_official` (`2025-11-10`, 2 members), `@codexsecret` (`2026-11-05`, Chinese AI coding group), `@arcana_secret` (`2026-06-11`, Persian tarot), `@aeternum_chat` (`2026-10-26`, empty), `@aeternum10` (`2025-08-09`, unrelated crypto chat), `@thesocietyofficial` (`2024-02-11`, ShibaDoge launchpad).
    - The remaining **`6` personal user accounts** and **`1` generic bot** (`@aeternum_bot`, empty description) do not expose creation timestamps via `/1?embed=1` (`null` in JSON) and show zero campaign indicators.
  - *(See [telegram_copycat_scan_2026-12-06.json](telegram_copycat_scan_2026-12-06.json).)*
- **Web indexes, Telegram analytics directories, X/Twitter & YouTube (`VERIFIED` negative in checked queries):**
  - Zero indexed entries for `aeternumsecret` on TGStat, Telemetr, Combot, TLGRM, or Lyzem.
  - Zero indexed X/Twitter, Bluesky, Discord invite, Pastebin, Rentry, Notion, Whop, Linktree, Carrd, Skool, or Beacons pages tied to `aeternumsecret` or a Dec 10 Arcana Aeternum initiation.
  - Passive `yt-dlp --flat-playlist` YouTube searches (`8` queries, `46` results inspected) returned **zero** Arcana Aeternum ARG explainer videos (all hits were unrelated *New World: Aeternum*, *Secret Level*, AI choir tracks, Pavel Kuznetsov's *Arcana Aeternum*, or generic news/music).
- **Related TikTok comment lead (`COMMUNITY-REPORTED`, documented in [`2026-12-06_gates-and-transmissions`](../2026-12-06_gates-and-transmissions/README.md)):**
  - Independent TikTok comments on `@initium.aeternum` and `@codex.aeternum` describe a second/knockoff page featuring a **`"white"` envelope** and a **`"December 10th"`** date (no time listed), whose profile reportedly leads via QR code to an unnamed Telegram group of **`~400` members** containing only the date. No specific `@handle`, TikTok video URL, or Telegram invite slug has been captured yet. *(If the group uses a private `t.me/+...` invite link or an arbitrary non-Latin handle, it will not surface via slug enumeration or web search until the TikTok page's QR card is archived.)*

### Disambiguated False Positives Filtered Out

Consistent with `Case-File/Hypotheses-And-Precedent.md` (§ Disambiguation):
- **Amazon Games *New World: Aeternum*** — Winter Convergence seasonal event (~Dec 10), Faction Initiation quests, Nighthaven Major Arcana cards (`#15 Temperance`, `#16 Devil/Tower`).
- **Prime Video *Secret Level* (S01E03)** — Dec 10 anthology premiere featuring a *New World: Aeternum* episode.
- **Unrelated esoteric / historical / music / web hits** — *The Fool Berlin* tarot workshop, Kappa Sigma historical founding (`1869-12-10`), `aeternum-inn.com` (electronic music collective), `janitorai.com` (roleplay), Pavel Kuznetsov (*Arcana Aeternum*), IconAI & *Lumen Orae* (*Initium Aeternum* choir tracks), `aeternum-society.com` / `aeternumsociety.com` (2024–2025 club), `codexaeternum.com` / `.io` (2025 domains).

---

## 4. Missing `[TRANSMISSION // 7A-15]` and `[TRANSMISSION // 7A-16]` (`VERIFIED` negative in audited archives)

- **`r/ArcanaAeternum` (`7` posts, `13` comments) & `r/ARG` `1yd1od6` (`3` comments):** **`0` hits** for `7A-15`, **`0` hits** for `7A-16` (also `0` for `7A-17`; `1` hit for `7A-14` in `1y8qq4n`).
- **Community Google Doc tracker:** `7A-15` (`2` hits) and `7A-16` (`2` hits) appear **solely** in negative statements (*"7A-15 and 7A-16 have not been found. Neither has shown up on the red or gold accounts yet."* and *"Where are 7A-15 and 7A-16?"*).
- **Web indexes / Pastebin / Rentry / Notion / GitHub / Wayback CDX:** **Zero** campaign hits. (`search_web` for `"7A-15" OR "7A-16" aeternum OR arcana` surfaced only *New World: Aeternum* Nighthaven Major Arcana card guides — false positive.)

---

## 5. `t.me/aeternumsecret` Live Delta & Message-ID Continuity (`VERIFIED`)

- **Web Preview Behavior:** Passive GET to `https://t.me/s/aeternumsecret` returned **`HTTP 302` -> `https://t.me/aeternumsecret`** (`2026-12-06T20:22:06Z` & `20:23:11Z`). Individual public embeds (`https://t.me/aeternumsecret/<id>?embed=1`) returned `HTTP 200` with body placeholder `"Please open Telegram to view this post"`, while still serving exact UTC second-precision `datetime`, `views`, numeric channel ID (`5756838303`), and live reaction counters. This behavior is consistent with Telegram's channel content-protection (`noforwards`) / web-preview restriction setting *(admin toggle itself was not inspected directly via MTProto)*.
- **Channel Bio (`20:22:06Z`):** Unchanged verbatim vs. `17:01Z` baseline.
- **Subscriber Growth (`17:01Z` -> `20:22:06Z`, elapsed `3h 21m` / `3.35 h`):**
  - Dec 4 afternoon (`COMMUNITY-REPORTED` via Google Doc): `156`
  - `2026-12-06 17:01 UTC` (`VERIFIED` baseline): **`2,087`**
  - `2026-12-06 20:22:06 UTC` (`VERIFIED` public card `2 344 subscribers`): **`2,344`** (**`+257`**, **`+12.3%`**, ~**`+76.7 subs/hr`**, **`15.03×`** vs. Dec 4).

### Monotonic Message-ID Audit (`id=1..45` via `?embed=1`, `2026-12-06T20:24:20Z`)

*Baseline note: From [Evidence/2026-12-06_telegram-aeternumsecret/README.md](../2026-12-06_telegram-aeternumsecret/README.md), Post 1–3 view counts (`2,528` / `2,510` / `403`) were captured at `16:54 UTC`; subscriber count (`2,087`) and updated Post 3 reactions (`❤️ 11->13`, `😐 2->3`) were captured at `17:01 UTC`.*

| Msg ID | Role | Exact Posted (UTC) | Views (`16:54Z`) | Views (`20:24Z`) | View Delta | Reactions (`20:24Z` vs. `16:54–17:01Z` baseline) |
| --- | --- | --- | ---: | ---: | --- | --- |
| `1` | `Channel created` service event | `2026-12-04T06:10:29Z` | — | — | — | — *(33m 10s before Post 1)* |
| `2–8` | **Absent (`Post not found`)** | *(between `06:10:29Z` & `06:43:39Z`)* | — | — | — | **`7` missing sequential IDs** *(see caveat below)* |
| `9` | Visible **Post 1** (Purpose) | `2026-12-04T06:43:39Z` | `2,528` | `2.81K` | `~+282` *(rounded)* | ⭐ `52` (`+0`), 🔥 `132` (`+4`), ❤️ `58` (`+2`), 👍 `40` (`+8`), 🗿 `16` (`+1`) |
| `10` | Visible **Post 2** (3 Gates) | `2026-12-04T09:50:26Z` | `2,510` | `2.79K` | `~+280` *(rounded)* | ⭐ `36` (`+0`), 👍 `278` (`+12`), ❤️ `62` (`+3`), 🔥 `41` (`-1`), 🗿 `18` (`+0`) |
| `11` | Visible **Post 3** (`OFFICIAL NOTICE`) | `2026-12-06T16:15:49Z` | `403` | **`928`** | **`+525` (`+130.3%`, `2.30×`)** | ⭐ `11` (`+0`), 👍 `125` (`+58`), ❤️ `20` (`+7`), 🔥 `5` (`+2`), 😐 `4` (`+1`) |
| `12–45` | **Absent (`Post not found`)** | — | — | — | — | **No Post 4+** exists as of `20:24:20Z` |

- **Paid Telegram ⭐ Star reactions:** Total across Posts 1–3 remains **`99`** (`52 + 36 + 11`, **`+0` delta** since `16:54–17:01Z`).
- **Key Continuity Proof (`9 -> 10 -> 11`):** Because Telegram assigns channel message IDs monotonically without reuse, consecutive IDs `9`, `10`, and `11` verify that **zero messages — including zero deleted posts or removed channel-photo/title service messages — were created between Post 1 (Dec 4 `06:43:39Z`), Post 2 (Dec 4 `09:50:26Z`), and Post 3 (Dec 6 `16:15:49Z`)**.
- **Pre-Post-1 Gap Caveat (`2–8`):** Telegram consumes sequential IDs for deleted draft/test messages **and** deleted service events (avatar uploads, title edits, pin notifications). It is **not** possible from public embeds alone to determine whether IDs `2–8` (`06:10:29–06:43:39Z`, Dec 4) were deleted content drafts or routine channel-setup service events.

---

## 6. Infrastructure Radar Re-Run & Certificate Transparency (`VERIFIED`)

Executed `python tools\infra_radar.py --crtsh` at **`2026-12-06 20:21:12 UTC`** (full LF output: [infra_radar_2026-12-06.txt](infra_radar_2026-12-06.txt)).

- **DNS (`228` candidate domains):** **`4` live** — unchanged vs. `17:43 UTC` (`aeternum-society.com`, `aeternumsociety.com`, `codexaeternum.com`, `codexaeternum.io`). All 4 are pre-existing 2024–2025 false positives.
- **Authoritative RDAP (`80` core domains):** **`76 / 80` unregistered (`HTTP 404`)**, **`4` registered** (identical creation/change dates and registrars vs. `17:43 UTC`).
- **TLS Certificates (`4` live domains):** Identical to baseline (`codexaeternum.com` Let's Encrypt `notBefore` `2026-09-09`, `codexaeternum.io` GoDaddy `2026-09-06`, `aeternumsociety.com` Google Trust Services `2026-11-15`, `aeternum-society.com` Google Trust Services `2026-11-08`).
- **Multi-Chain DexScreener (`6` queries):** `0` pairs for `aeternumsecret`, `arcana.aeternum`, `initium.aeternum`, `codex.aeternum`; `3` unrelated pairs for `arcana aeternum` (`Farcana FAR`, `Arcana ARCN`); `30` generic keyword pairs for `accept or regret` (no campaign match).
- **Solana Jupiter Lite API (`10` queries):** `1` match for `arcana.aeternum` -> dormant Nov 29 Moonshot ticker-squat `EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon` (`holders=6`, `liq=$31.49`, `created=2026-11-29T00:46:24Z`); `0` matches across the other `9` queries.

### Certificate Transparency (`crt.sh` + CertSpotter Supplemental)

Full supplemental log: [ct_supplemental_2026-12-06.txt](ct_supplemental_2026-12-06.txt).

| Query / Domain | `tools/infra_radar.py --crtsh` (`20:21Z`, 20 s) | `crt.sh` Retry (`20:26Z`, 45 s) | CertSpotter API (`20:26–20:31Z`) |
| --- | --- | --- | --- |
| `%aeternumsecret%` | `HTTP 502 Bad Gateway` | `HTTP 502 Bad Gateway` | — |
| `%arcanaaeternum%` | `HTTP 200` (`raw=0`) * | — | — |
| `%arcana-aeternum%` | `HTTP 502 Bad Gateway` | `HTTP 502 Bad Gateway` | — |
| `%initiumaeternum%` | `Read timeout` | `HTTP 502 Bad Gateway` | — |
| `%aeternumchannel%` | `Read timeout` | `Read timeout` | — |
| `%aeternumsociety%` | `HTTP 200` (`raw=0`) * | — | — |
| `%acceptorregret%` | `HTTP 200` (`raw=0`) * | — | — |
| `%codexaeternum%` | — | `HTTP 200` (`raw=0`) * | — |
| `aeternumsociety.com` *(control)* | — | **`HTTP 200` (`raw=80, unique=3`)** | **`HTTP 200` (`issuances=12`)** |
| `aeternum-society.com` *(control)* | — | `HTTP 502 Bad Gateway` | — |
| `aeternumsecret.com` | — | `HTTP 502 Bad Gateway` | `HTTP 200` (`issuances=0`) |
| `aeternumsecret.xyz` | — | — | `HTTP 200` (`issuances=0`) |
| `aeternumsecret.io` | — | — | `HTTP 200` (`issuances=0`) |
| `aeternum-secret.com` | — | — | `HTTP 200` (`issuances=0`) |
| `arcanaaeternum.com` | — | — | `HTTP 200` (`issuances=0`) |
| `arcana-aeternum.com` | — | — | `HTTP 200` (`issuances=0`) |
| `initiumaeternum.com` | — | — | `HTTP 200` (`issuances=0`) |
| `aeternumchannel.com` | — | — | `HTTP 200` (`issuances=0`) |
| `acceptorregret.com` | — | — | `HTTP 200` (`issuances=0`) |
| `theaeternumchannel.com` | — | — | `HTTP 429 Too Many Requests` *(stopped)* |

*\* **Important `crt.sh` methodology caveat (`VERIFIED`):** Wildcard patterns wrapped as `%keyword%` without a dot (`%aeternumsociety%`, `%codexaeternum%`) returned **`raw=0`** even though exact lookup `aeternumsociety.com` returned **`raw=80` (`unique=3`)** on `crt.sh` and **`12` issuances** on CertSpotter. Treat `raw=0` from `%keyword%` queries in `tools/infra_radar.py` as inconclusive rather than proof of non-issuance; use exact-domain queries against CertSpotter (or dotted `%.domain.tld` when `crt.sh` is healthy).*
