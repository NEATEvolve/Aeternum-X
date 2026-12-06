# TikTok Three-Gate Inventory, Hidden-Layer Audit & Transmission Hunt (2026-12-06)

**Capture window:** `2026-12-06T20:21:08Z` – `2026-12-06T20:43:25Z` (all timestamps strictly UTC)  
**Scope:** Complete passive audit of **110 / 110 (`100%`) live videos** across all three official TikTok Invitation Gates (`@arcana.aeternum`, `@initium.aeternum`, `@codex.aeternum`), plus `2,134` top public comments (`1,090` + `648` + `396`), `51` candidate copycat TikTok handles, and public web-index checks.  
**Access & ethics note:** Passive unauthenticated OSINT only (`yt-dlp 2025.10.22`, standard public HTTP `GET`, and `search_web`). **Zero** DMs, comments, signups, payments, CAPTCHA solves, or login-wall bypasses. One minor transient endpoint gap and one unauthenticated API restriction are documented verbatim below. Raw `.mp4` downloads, HTML captures, and JSONL dumps stay strictly local under gitignored `ignored/swarm-tiktok/`.

---

## Executive Summary

| Open Question | Verdict | Tag |
| --- | --- | --- |
| **1. Three-gate live catalog & divergence audit** | All **3** accounts live and mutually configured (`followingCount: 2`, `friendCount: 2`), totaling **`39,501` followers**, **`196,076` profile hearts**, and **`2,932,191` views across `110` videos**. All hidden layers (gold-masked figure, Base64 transmissions, QR outro cards, and audio spectrograms) occur **exclusively on `@arcana.aeternum` (black)**. **`@initium.aeternum` (`36/36`, red)** and **`@codex.aeternum` (`28/28`, gold)** are pure viral-clip repost funnels with **0** gold-masked overlays, **0** Base64 overlays, **0** QR outro cards, and **0** audio spectrograms — yet both share the exact same bare paper-slide envelope SFX template (`xcorr = 0.70–0.82`) and reuse identical source clips with `@arcana.aeternum`. | `VERIFIED` |
| **2. Missing `[TRANSMISSION // 7A-15]` & `[TRANSMISSION // 7A-16]`** | **Not found (`0` hits)** across all **`110 / 110`** downloaded videos (watermark-masked pixel scan), **`110`** captions, **`3`** bios, **`2,134`** scanned public comments, and web indexes. `@arcana.aeternum` jumps directly from **4 × `7A-14`** (`#28–#25`, `2026-11-28T14:56:42Z` – `2026-11-29T17:07:25Z`, `NCC >= 0.9935`) to **15 × `7A-17`** (`#24–#10`, `2026-11-30T19:10:34Z` – `2026-12-04T19:27:06Z`, `NCC >= 0.9936`) across a **`26.05 h`** gap (the account's longest inter-post gap; whether `7A-15`/`7A-16` were skipped, unpublished, or deleted is unknown). | `VERIFIED` *(absence in current 110-video corpus)* |
| **3. Disavowed `"10 December"` Initiation copycats** | **No exact copycat `@handle` confirmed** via `51` passive `.aeternum`/`arcana*` TikTok profile checks (`12` exist, all created `2021-03-12` – `2026-10-08`, unrelated pre-campaign accounts) or public web search (disambiguated from *New World: Aeternum*'s Dec 10, 2024 Winter Convergence). However, **public TikTok comments** on `@initium.aeternum` and `@codex.aeternum` describe a separate Dec 10 page linking via QR to a ~400-member Telegram group plus a `"knockoff white"` envelope. | `VERIFIED` *(51-handle negative probe)* / `COMMUNITY-REPORTED` *(comment leads)* |

> **46th `@arcana.aeternum` video captured live:** Initial `yt-dlp --flat-playlist` at `2026-12-06T20:21:08Z` returned `45` items. Nineteen seconds later (`2026-12-06T20:21:27Z`), `@arcana.aeternum` published `#01` (`7716288732235681038`, `"Accept or Regret the choice is yours."`, Era 3 Spectrogram v2), bringing the profile HTML `videoCount` at `2026-12-06T20:22:21Z` and full playlist download to **`46`**.

---

## 1. Live Profile Snapshots & Metadata (`VERIFIED`)

Fetched via single passive `GET https://www.tiktok.com/@<handle>` at **`2026-12-06T20:22:21Z`** (`HTTP 200`, `webapp.user-detail`, `statusCode: 0`). Exact counts from `statsV2`:

| Field | `@arcana.aeternum` (Black) | `@initium.aeternum` (Red) | `@codex.aeternum` (Gold) |
| --- | --- | --- | --- |
| **Nickname** | `Arcana.Aeternum` | `Initium.Aeternum` | `Codex.Aeternum` |
| **Numeric User ID** | `7711064258562081805` | `7666949009932157985` | `7713293957245273090` |
| **Snowflake `uid >> 32` (UTC)** | `2026-11-22T18:27:34Z` | `2026-07-26T21:17:52Z` *(see note)* | `2026-11-28T18:39:56Z` |
| **Profile `createTime` (UTC)** | `2026-11-22T18:27:45Z` | `2026-11-28T19:50:21Z` | `2026-11-28T18:40:26Z` |
| **`uniqueIdModifyTime`** | `0` *(never changed)* | `2026-11-28T19:50:54Z` | `2026-11-28T18:40:45Z` |
| **`nickNameModifyTime` (UTC)** | `2026-11-22T18:28:18Z` | `2026-11-28T19:50:56Z` | `2026-11-28T18:40:43Z` |
| **Avatar CDN Bucket** | `tos-useast8-avt-0068-tx2` *(US)* | `tos-maliva-avt-0068` *(global)* | `tos-maliva-avt-0068` *(global)* |
| **Followers (`statsV2`)** | **`20,594`** *(rounded `20,600`)* | **`14,860`** *(rounded `14,900`)* | **`4,047`** |
| **Following / `friendCount`** | `2` / `2` | `2` / `2` | `2` / `2` |
| **`followingVisibility`** | `1` | `1` | `1` |
| **Hearts (`statsV2`)** | `105,336` *(rounded `105,300`)* | `76,449` *(rounded `76,400`)* | `14,291` *(rounded `14,300`)* |
| **Videos Reported / Downloaded** | `46` / **`46`** | `36` / **`36`** | `28` / **`28`** |
| **Sum of Video Views / Likes / Cmts** | `1,891,749` / `105,437`\* / `6,650` | `797,507` / `76,338`\* / `5,475` | `242,935` / `14,286`\* / `1,719` |
| **Active Story (`UserStoryStatus`)** | `1` *(active)* | `1` *(active)* | `0` |
| **Bio Link (`bioLink`)** | `null` | `null` | `null` |
| **Bio (`signature`)** | *(verbatim below)* | `""` *(empty)* | `""` *(empty)* |
| **First Upload (UTC)** | `2026-11-22T18:44:50Z` | `2026-11-28T20:10:17Z` | `2026-11-28T19:03:45Z` |
| **Latest Upload (UTC)** | `2026-12-06T20:21:27Z` | `2026-12-06T19:46:18Z` | `2026-12-06T16:32:36Z` |
| **Unique Captions** | `35` variants | `1` (`"Accept or Regret."` ×36) | `4`\* (`"Accept or regret."` ×16, `"Now or never."` ×12 incl. trailing-space variants) |

*\*Item-level like sums differ slightly from `statsV2.heartCount` because TikTok rounds high-like video counts (e.g., `26,800`, `27,100`, `51,100`) to the nearest hundred.*

### `@arcana.aeternum` Bio (Verbatim, `VERIFIED` `2026-12-06T20:22:21Z`)

```text
New Order: 1 January
No Crypto. No Course. This is not a GAME.
Those who remain will do so by choice. Those who enter will do so with intent. 
The ORDER begins.
```

> **Note:** The line `"No Crypto. No Course. This is not a GAME."` explicitly addresses the three hypotheses discussed in public threads (memecoin launch, `xiii.sol`-style paid course funnel, and ARG). As with any self-description ahead of `Dec 15–20` and `Jan 1, 2027`, it records the operator's **claim**, not an independently verifiable future guarantee.

### Notable Account Metadata Observations (`VERIFIED`)

- **Companion launch timing:** `@codex.aeternum` (`18:40:26Z`) and `@initium.aeternum` (`19:50:21Z`) both came online on **`2026-11-28`** — right between `@arcana.aeternum`'s first `7A-14` upload (`#28`, `14:56:42Z`, cursive `8pm GMT`) and its clock-update switch (`#27`, `20:21:49Z`, typewriter `6PM GMT`).
- **`@initium.aeternum` snowflake offset:** For `@arcana.aeternum` and `@codex.aeternum`, `int(user_id) >> 32` precedes `createTime` by `11 s` and `30 s`, respectively. For `@initium.aeternum` (`7666949009932157985`), `uid >> 32` yields `1785100672` (`2026-07-26T21:17:52Z`) — **~125 days earlier** than `createTime` (`2026-11-28T19:50:21Z`). On TikTok, an older UID alongside a newer `createTime` can reflect pre-allocated/unfinished signup state or account repurposing; this report logs the numeric offset without asserting the exact cause.
- **Avatar CDN bucket split:** `@arcana.aeternum` stores its avatar in `tos-useast8-avt-0068-tx2` (US bucket), whereas both `@initium.aeternum` and `@codex.aeternum` use `tos-maliva-avt-0068` (non-US/global Maliva bucket).
- **Mutual-follow status (API restriction logged):** All three profiles report `followingCount: 2` and `friendCount: 2` (`VERIFIED`, consistent with a mutual 3-account triangle), matching `t.me/aeternumsecret` Post 2 (`VERIFIED`) and community checks (`CORROBORATED`). However, direct unauthenticated `GET https://www.tiktok.com/api/user/list/?aid=1988&count=10&scene=21&secUid=<secUid>` returned **`HTTP 200`, `0 bytes`** for all three accounts (no auth bypass attempted), so the exact two followed handles per account were not enumerated directly from that endpoint in this run.
- **Transient re-dump failure:** A secondary `yt-dlp --flat-playlist` call to `https://www.tiktok.com/@arcana.aeternum` at `2026-12-06T20:27:58Z` (while three parallel downloads ran) returned `EXIT=1`: `ERROR: [tiktok:user] arcana.aeternum: Unable to extract secondary user ID`. Metadata for the 46th video (`7716288732235681038`) was fetched directly via single-video `yt-dlp --dump-json` (`EXIT=0`).

### Posting Cadence (`VERIFIED`)

- **Daily volume:** `@arcana.aeternum`: `1–6` posts/day (`avg 3.07/day` over 15 days, peak `6` on Dec 4, trough `1` on Nov 30). `@initium.aeternum`: `1–6` posts/day (`avg 4.00/day` over 9 days). `@codex.aeternum`: `1–5` posts/day (`avg 3.11/day` over 9 days).
- **UTC hour distribution (`n = 110`):** Strongly clustered in **`08:00–21:59 UTC`** across all three accounts (`arcana` peak `13–20Z`; `initium` peak `13Z`/`17Z`/`20Z`; `codex` peak `12Z`/`14Z`/`16Z`), with only 5 total uploads between `00:00` and `06:59 UTC` (`arcana` `2` at `01Z`; `codex` `1` at `03Z` & `1` at `04Z`; `initium` `1` at `05Z`).
- **Audio tracks:** `110 / 110` labeled `original sound` by each respective account.

---

## 2. Complete 11-Stage Template & Hidden-Layer Evolution (`@arcana.aeternum`, `46 / 46`, `VERIFIED`)

![Four envelope card variants across the three TikTok gates](three_gates_envelope_cards.png)

All 46 downloaded `@arcana.aeternum` `.mp4` files were audited for opening visual overlay, invitation card font/time, watermark-masked bottom-band Base64 text (`y = 79%–98%`), upper-band text (`y = 0%–25%`), OpenCV QR code detection, and envelope audio spectrograms/correlations (`gates_video_inventory_2026-12-06.json` holds every row and SHA-256).

| Stage | Playlist Indices | Count | UTC Window | Duration(s) | Envelope Fade / Card | Gold Mask (`3–9 s`) | Base64 Text | QR Outro (`30–36.5 s`) | Audio Era |
| --- | --- | ---: | --- | --- | --- | :---: | :---: | :---: | --- |
| **0** | `#46`–`#30` | 17 | `Nov 22 18:44Z` – `Nov 27 14:11Z` | `31.30 s` | Slow fade from `~5 s`; gold cursive **`8pm GMT`** | No | None | None | Era 1 — Bare SFX |
| **1** | `#29` | 1 | `Nov 27 19:38:11Z` | `31.30 s` | Standard outro; gold cursive **`8pm GMT`** | **YES (debut)** | None | None | Era 1 — Bare SFX |
| **2** | `#28` *(bullet clip)* | 1 | `Nov 28 14:56:42Z` | `31.30 s` | Standard outro; gold cursive **`8pm GMT`** | YES | **`7A-14` (debut)** | None | Era 1 — Bare SFX |
| **3** | `#27`–`#25` | 3 | `Nov 28 20:21:49Z` – `Nov 29 17:07:25Z` | `26.87–29.97 s` | Standard outro; typewriter **`6PM GMT`** | YES | **`7A-14`** | None | Era 1 — Bare SFX |
| — | *Gap: `26.05 h`* | *0* | *`Nov 29 17:07:25Z` -> `Nov 30 19:10:34Z`* | — | *Longest inter-post gap on `@arcana.aeternum`* | — | *(`7A-15`/`16` absent)* | — | — |
| **4** | `#24`–`#13` | 12 | `Nov 30 19:10:34Z` – `Dec 4 13:25:58Z` | `30.23–40.90 s` | Standard outro; typewriter **`6PM GMT`** | YES | **`7A-17` (debut)** | None | Era 1 — Bare SFX |
| **5** | `#12`–`#10` | 3 | `Dec 4 14:29:56Z` – `Dec 4 19:27:06Z` | `36.57 s` | Standard outro; typewriter **`6PM GMT`** | YES | **`7A-17`** | **`t.me/aeternumsecret`** | Era 1 — Bare SFX |
| **6** | `#09` | 1 | `Dec 4 22:53:49Z` | `36.57 s` | Standard outro; typewriter **`6PM GMT`** | YES | **Dropped (`None`)** | **`t.me/aeternumsecret`** | Era 1 — Bare SFX |
| **7** | `#08` *(Cruise Ship)* | 1 | `Dec 5 13:42:14Z` | `44.13 s` | **Mid-video** (`20.7–29.5 s`); typewriter `6PM GMT` | YES | None | None | Era 1 — Bare SFX |
| **8** | `#07` *(ice block, 331.4K views)* | 1 | `Dec 5 15:27:55Z` | `20.30 s` | Short outro (`12–20 s`); typewriter `6PM GMT` | YES | None | None | Era 1 — Bare SFX |
| **9** | `#06`–`#04` | 3 | `Dec 5 17:46:55Z` – `Dec 6 01:08:43Z` | `29.53 s` | Standard outro; typewriter **`6PM GMT`** | YES | None | None | **Era 2 — Spectrogram v1** |
| **10** | `#03`–`#01` | 3 | `Dec 6 11:14:57Z` – `Dec 6 20:21:27Z` | `29.53 s` | Standard outro; typewriter **`6PM GMT`** | YES | None | None | **Era 3 — Spectrogram v2** |

### Key Transition Videos & Baseline Matches (`VERIFIED`)

| Index | TikTok ID | Upload (UTC) | `vid:` Suffix | Prior Local Alias / Notes | Caption (Verbatim) |
| --- | --- | --- | --- | --- | --- |
| `#01` | `7716288732235681038` | `2026-12-06T20:21:27Z` | `...43f6ag` | **New 46th video** (glowing hand); Spec v2 (`r_v2 = 0.9827`) | `Accept or Regret the choice is yours.` |
| `#02` | `7716235378859969823` | `2026-12-06T16:54:23Z` | `...e95e0g` | **`Newest.m4v`** (tractor/rope); Spec v2 (`r_v2 = 1.0000`) | `Accept or Regret the council is formed. Checkout the highlight and join to stay updated.` |
| `#03` | `7716147652441804063` | `2026-12-06T11:14:57Z` | `...jsldi0` | **`Dog1.m4v`** (puppy/prosthetics); Spec v2 debut (`r_v2 = 1.0000`) | `Seek the sound. Check the highlight to stay updated.` |
| `#04` | `7715991672982670623` | `2026-12-06T01:08:43Z` | `...i0j3h0` | Stomach animation; Spec v1 (`r_v1 = 1.0000`) | `Accept or regret. Follow to accept.` |
| `#05` | `7715917962963586334` | `2026-12-05T20:22:42Z` | `...2lrt50` | **`Download.m4v`** (morgue/body bag); Spec v1 (`r_v1 = 1.0000`) | `HEAR THE WIND. Follow to accept checkout highlight to stay updated.` |
| `#06` | `7715877794655374606` | `2026-12-05T17:46:55Z` | `...b87scg` | **`Dog2.m4v`** (dog/wheelchair); **Spec v1 debut** (`r_v1 = 1.0000`) | `What you see is only the layer. The voice conceals the truth beneath it.` |
| `#07` | `7715842019314126110` | `2026-12-05T15:27:55Z` | `...63rnfg` | Block of ice (`20.30 s`, **`331,400` views**); bare SFX (`qw_rms = -63.59 dB`) | `Accept or Regret.` |
| `#08` | `7715814694346362126` | `2026-12-05T13:42:14Z` | `...781q80` | **`Cruise-Ship.m4v`** (`44.13 s`, mid-video envelope); bare SFX | `We Hear You. Follow to accept the invitation check highlight to join.` |
| `#09` | `7715585825198640414` | `2026-12-04T22:53:49Z` | `...98os0g` | QR outro (`https://t.me/aeternumsecret`), **drops `7A-17`** (`clean_mx = 1.5/255`) | `Accept or Regret.` |
| `#10` | `7715532573555903775` | `2026-12-04T19:27:06Z` | `...e1v8m0` | **`Transmission-7A-17.m4v`** (ostrich egg); `7A-17` + QR | `Accept or regret. Join to stay updated.` |
| `#12` | `7715455982318488863` | `2026-12-04T14:29:56Z` | `...uvrpkg` | First QR outro card; same clip as `@codex #09` (`+91 s` later) | `Accept or Regret. Join for updates.` |
| `#14` | `7715369438635134239` | `2026-12-04T08:54:06Z` | `...ggoui0` | First caption citing Highlight Telegram channel (`+2 h 11 m` after TG Post 1) | `Accept or Regret. Join the channel in highlight for updates.` |
| `#20` | `7714778887779110157` | `2026-12-02T18:42:45Z` | `...bq07n0` | `40.90 s` grocery-store clip (longer intro); standard `7A-17` (`NCC = 0.99498`) | `They shall see. Follow to accept the invitation.` |
| `#24` | `7714043954500554014` | `2026-11-30T19:10:34Z` | `...k62dlg` | **First `[TRANSMISSION // 7A-17]`** *(1 day earlier than prior `"Dec 1"` estimate)* | `The World Shall See. Follow to accept the invitation.` |
| `#25` | `7713641125629709599` | `2026-11-29T17:07:25Z` | `...gul1ng` | **`Transmission-7A-14.m4v`** (revolving door, `256,800` views); last `7A-14` | `Accept or Regret the choice is yours.` |
| `#27` | `7713320152548298015` | `2026-11-28T20:21:49Z` | `...61g6ug` | Tsunami baby; **first typewriter `6PM GMT`**; same clip as `@initium #36` (`+11 m 32 s`) | `ACCEPT // OR REGRET CLOCK STATUS: UPDATED` |
| `#28` | `7713236222688152845` | `2026-11-28T14:56:42Z` | `...m08mv0` | Shooting-range bullet clip (Zack D. Films `XlN1Ms4T6NU`); **first `7A-14`**, cursive `8pm GMT` | `Codename Invoked. Accept or Regret.` |
| `#29` | `7712937828769893663` | `2026-11-27T19:38:11Z` | `...msk5ig` | **Exact debut of gold-masked figure overlay**; cursive `8pm GMT`, no Base64 | `Accept or Regret.` |
| `#30` | `7712853438815653151` | `2026-11-27T14:11:02Z` | `...s8drqg` | Last Stage-0 clip (no gold mask; slow envelope fade from `~5 s`) | `ACCEPT or REGRET. The choice is yours.` |
| `#35` | `7712093716978093342` | `2026-11-25T13:02:38Z` | `...qdshe0` | Highest-viewed video across all 3 gates (**`571,600` views**) | `Accept or Regret the choice is yours.` |
| `#46` | `7711068643764817165` | `2026-11-22T18:44:50Z` | `...j9knbg` | Earliest upload on `@arcana.aeternum` (`+17 m 05 s` after account `createTime`) | `Follow to Accept the Invitation.` |

*Note on Stage 0 (`#46–#30`):* Multi-video high-pass averaging (`n = 68` frames) confirmed `#46–#30` contain **no gold-masked figure**; instead they run an extended `~12 s` linear opacity fade-in of the closed black envelope beginning near `t = 5 s` and turning fully opaque around `t = 17 s`. Starting at `#29`, the gold-masked figure replaces that early window (`t = 3–9 s`), verified individually across all **`29 / 29`** clips (`#01–#29`).

---

## 3. Companion Gate Audits: `@initium.aeternum` (`36/36`) & `@codex.aeternum` (`28/28`) (`VERIFIED`)

![Isolated gold-masked portrait extracted by subtracting frame-synced initium #32 from arcana #28](isolated_gold_mask_arc28_minus_ini32.png)

### `@initium.aeternum` (Red Envelope — 36 / 36 Audited)

- **Template:** `36 / 36` splice a reposted viral/3D clip (multiple retain visible `ZACK D. FILMS` watermarks, e.g., `#04`, `#05`, `#09`, `#34`) to a red wax-sealed envelope fading in around `t = 17–19 s` and opening to typewriter **`JANUARY 1ST, 6PM GMT`** (`"FEW ARE CALLED TO SEEK. / FEWER STILL SHALL ENTER."`).
- **Duration shift:** `#36–#26` (`2026-11-28T20:10Z` – `2026-11-30T17:20Z`, `11` clips) are `30.93 s`; `#25–#01` (`2026-11-30T20:38Z` – `2026-12-06T19:46Z`, `25` clips) are `29.80 s` (`~1.13 s` earlier splice timestamp, identical red `6PM GMT` card).
- **Caption:** Identical `"Accept or Regret."` on `36 / 36` uploads. Top viral post: `#08` (`7715551001012489511`, `2026-12-04T20:38:29Z`, **`375,400` views**, `51,100` likes, `2,432` comments).
- **Hidden-layer checks (all negative):**
  - **Gold-masked figure:** **0 / 36.** Multi-video high-pass averaging across `t = 1, 3, 5, 7, 9, 11, 13, 15 s` (`36` clips) is completely blank. Direct pairwise subtraction on frame-synced shared source clips isolates the portrait **exclusively** on `@arcana.aeternum` (`arc#28 − ini#32`: `top_ROI mean = 8.01` vs. `ini#32 − arc#28 = 0.86`; `arc#27 − ini#36`: `6.46` vs. `1.49`). Averaging `36` frames (`5.0–8.5 s`) of `4.5× max(arc#28 − ini#32, 0)` cleanly reveals the static portrait (gold mask with vertical forehead seam, white shirt, crimson tie, dark suit, candelabra on left; the left white cuff edge is clearly visible in the crop while the right cuff, hands, and black gloves fall at/below the lower crop border) with a black negative control (`isolated_gold_mask_arc28_minus_ini32.png`).
  - **Base64 text:** **0 / 36** flagged (`clean_max <= 10.0/255` and `hp_max <= 5.0/255` after watermark masking).
  - **QR outro cards:** **0 / 36.**
  - **Audio spectrograms:** **0 / 36.** All `36 / 36` envelope tails correlate with `#01` at **`r = 0.93465 – 1.00000`** (`qw_db = -90.20` to `-90.24 dB`), and `initium #01` correlates with `@arcana.aeternum #10`'s bare SFX at **`r = 0.69792`**. Visual `extract_spectrogram.py` plots of `#01` and `#36` confirm pure bare paper-slide SFX.

### `@codex.aeternum` (Gold Envelope — 28 / 28 Audited)

- **Template:** `28 / 28` splice a reposted viral/3D clip (multiple retain visible `ZACK D. FILMS` logos, e.g., `#03`, `#14`, `#18`, `#23`) to a gold wax-sealed envelope fading in around `t = 15 s` and opening to amber/gold typewriter **`JANUARY 1ST, 6PM GMT`**.
- **Duration outliers resolved:** `#05` (`7715802847094279446`, `28.53 s`) and `#04` (`7715864505682545942`, `27 s` source) simply use `3–4 s` longer intro clips (`18–19 s` vs. `15 s`) before splicing the identical gold envelope. The extra `~4 s` in downloaded files `#04` (`31.10 s`) and `#07` (`28.47 s`) were visually verified as TikTok's standard `download`-format end-card bumper (`TikTok / @codex.aeternum`), not an operator outro.
- **Exact duplicate re-upload:** `#20` (`7714267277142625559`, `2026-12-01T09:37:04Z`, `747` views, `"Now or never."`) and `#19` (`7714376383295704342`, `2026-12-01T16:40:23Z`, `24,200` views, `"Accept or regret."`) are the **identical chess-table clip** — exact same file size (**`3,091,430` bytes**), differing in only **`41` bytes** (MP4 container `vid:`/metadata fields). Top viral post: `#13` (`7715050520133651734`, `2026-12-03T12:16:28Z`, **`148,000` views**, `9,815` likes, `896` comments).
- **Hidden-layer checks (all negative):**
  - **Gold-masked figure:** **0 / 28.** Multi-video high-pass average (`t = 1..13 s`, `28` clips) is completely blank. Pairwise subtraction of shared `"half the universe dies"` clip (`arc#12 − cod#09` at `t = 7.00 s`) gives `top_ROI mean = 11.41` vs. `cod#09 − arc#12 = 1.42`.
  - **Base64 text:** **0 / 28** (`hp p99.8 = 1.8–4.0/255`; isolated max `11.8–12.7` reflects gold dust speckles and spotlight vignette, visually verified blank across all 28 strips).
  - **QR outro cards:** **0 / 28.**
  - **Audio spectrograms:** **0 / 28.** All `28 / 28` envelope tails correlate with `#01` at **`r = 0.76234 – 0.96816`** (minor codec variance between `h264_540p` and `download` files). `codex #01` correlates at **`r = 0.80447`** with `@arcana.aeternum #10` and **`r = 0.81771`** with `@initium.aeternum #01`, proving **all three gates share one base envelope SFX template**. Visual `extract_spectrogram.py` plots of `#01`, `#05`, and `#28` confirm bare paper-slide SFX with a `~12.0 kHz` low-pass ceiling.

![Four-panel spectrogram comparison across initium #01, codex #01, arcana #07 bare SFX, and arcana #01 Spectrogram v2](three_gates_spectrogram_comparison.png)

### Cross-Gate Reused Source Clips (`VERIFIED`)

| Source Clip Motif | `@arcana.aeternum` | `@initium.aeternum` | `@codex.aeternum` | Time Offset / Note |
| --- | --- | --- | --- | --- |
| *"the special clay"* (`ZACK D. FILMS`) | `#31` `7712604122175884575` (`Nov 26 22:03Z`) | `#34` `7713586831962475809` (`Nov 29 13:36Z`) | `#18` `7714384803726134551` (`Dec 1 17:13Z`) | Appears on **all 3 gates** |
| *"half the universe dies"* | `#12` `7715455982318488863` (`Dec 4 14:29:56Z`) | — | `#09` `7715455629262851330` (`Dec 4 14:28:25Z`) | Uploaded **`91 s` apart** |
| Tsunami baby (*"arms"*) | `#27` `7713320152548298015` (`Nov 28 20:21:49Z`) | `#36` `7713317224441744673` (`Nov 28 20:10:17Z`) | — | Uploaded **`11 m 32 s` apart** |
| Shooting-range bullet (*"upward"*, `XlN1Ms4T6NU`) | `#28` `7713236222688152845` (`Nov 28 14:56:42Z`) | `#32` `7713644969138998567` (`Nov 29 17:22:10Z`) | — | Used for `arc#28 − ini#32` mask isolation |
| Window fall (*"but crashed into"*) | `#40` `7711420352835980574` (`Nov 23 17:29:51Z`) | `#18` `7714634180163816737` (`Dec 2 09:20:52Z`) | — | Early `arcana` slow fade vs. clean `initium` |

*Uninvolved creator note:* Third-party creator **Zack D. Films** appears exclusively as an uncredited source of borrowed 3D animation clips; nothing connects Zack D. Films to operating any of the three accounts.

---

## 4. Hunt for Missing `[TRANSMISSION // 7A-15]` & `[TRANSMISSION // 7A-16]`

![All 19 Base64 transmission bottom-band averages on @arcana.aeternum (#10-#24 are 7A-17; #25-#28 are 7A-14)](arcana_all_19_transmissions_strip.png)

- **Video pixel audit (`VERIFIED`, `110 / 110` videos):** Watermark-masked lower-band averaging (`y = 79%–98%`) across all `46` `@arcana.aeternum` videos produced a razor-sharp binary separation:
  - **Exactly `4` clips carry `[TRANSMISSION // 7A-14]`** (`#28–#25`, `clean_mx = 44.2–46.5/255`, `mean = 1.32–1.40`, normalized cross-correlation vs. `#25`: **`0.99353 – 0.99997`**).
  - **Exactly `15` clips carry `[TRANSMISSION // 7A-17]`** (`#24–#10`, `clean_mx = 46.9–49.8/255`, `mean = 1.90–1.99`, normalized cross-correlation vs. `#10`: **`0.99356 – 1.00000`**).
  - **Remaining `27` `@arcana.aeternum` clips** (`#01–#09`, `#29–#46`): **`clean_mx = 1.0–1.9/255`** (blank). `#09` (`7715585825198640414`, `36.57 s`) was additionally checked second-by-second across `t = 18–35 s` and confirmed blank during its `23–29 s` open envelope despite keeping the `https://t.me/aeternumsecret` QR outro card (`30–36.5 s`).
  - **All `4` QR outro cards (`#09–#12`)** decode via `cv2.QRCodeDetector` cleanly to **`https://t.me/aeternumsecret`**.
  - **All `36` `@initium.aeternum` & `28` `@codex.aeternum` clips:** `0` Base64 overlays.
  - **Upper-band check (`y = 0%–25%`):** `0` hidden text overlays (peak high-pass values reflect the spotlight cone / top flap crease).
- **Captions, bios & public comments (`VERIFIED`, negative):** `0` mentions of `7A-15` or `7A-16` in any of the `110` captions, `3` bios, or `2,134` scanned public comments (`1,090` `@arcana.aeternum` + `648` `@initium.aeternum` + `396` `@codex.aeternum`; `0` author-pinned or official-account replies observed in those pages). Note: one commenter on `@arcana.aeternum #15` (`7715177887804050719`) posted `"The truth beyond the veil is only the beginning"` — our pixel strip proves `#15` actually displays the exact standard `7A-17` payload (`NCC = 0.99393`), making that comment a mis-transcription.
- **Web index (`VERIFIED`, negative):** Searching `"7A-15" OR "7A-16"` with `aeternum`/`arcana.aeternum` returned only unrelated hits (*New World: Aeternum* Arcana trade skill guides and *The Rookie* LAPD callsigns).
- **Inter-post gap analysis (`VERIFIED` timing; cause `UNVERIFIED`):** The single largest inter-post gap across `@arcana.aeternum`'s entire 15-day history is **`26.05 h`** — between `#25` (`2026-11-29T17:07:25Z`, last `7A-14`) and `#24` (`2026-11-30T19:10:34Z`, first `7A-17`). Because other routine overnight gaps reach `20.83–23.24 h` (e.g., Dec 1–2 `23.24 h`), this gap is consistent with either intentionally skipped numbering, unpublished drafts, or 1–2 deleted Nov 30 posts.

---

## 5. Disavowed `"10 December"` Initiation & Copycat Scan

1. **51-handle passive TikTok probe (`VERIFIED` negative — see [`copycat_probe_2026-12-06.json`](copycat_probe_2026-12-06.json)):** Probed `51` `*.aeternum`, `aeternum.*`, `arcana*`, `initium*`, and `codex*` handle variants via single unauthenticated `GET`. **`39` returned not found / unavailable**; **`12` exist**, and **all `12 / 12` predate November 2026** (`2021-03-12` to `2026-10-08` — unrelated pre-existing tarot, horology, funeral business, ministry, roleplay, streetwear/spirituality, or empty personal accounts; **0 Nov–Dec 2026 copycats**). One personal phone number in `@aeternum.official`'s unrelated pre-campaign bio is redacted and omitted from all committed files.
2. **Web index (`VERIFIED` negative w/ disambiguation):** Queries for `("10 December" OR "December 10" OR "Dec 10")`, `"white envelope"`, `"copycat"`, and `"the society"` returned no indexed TikTok handle or URL for the Dec 10 impersonator. Filtered false positives: *New World: Aeternum*'s Dec 10, 2024 Winter Convergence / *Secret Level* event, *Codex Eternum* indie game devlogs, Boise's *Found Camera Project*, and local historical/governance societies.
3. **Anonymized public TikTok comment leads (`COMMUNITY-REPORTED` — no raw private usernames recorded):**
   - `@initium.aeternum` `7715181053534604583` (`2026-12-03T20:42:55Z`): commenter reported *"4 pages posting stuff like this and 2 of them say jan 1st at 8pm, 1 says jan 1st at 6pm and another says dec 10th no time... and one page led me to a telegram group"*; a reply added: ***"there's another page on here with a December 10th date and if you scroll the page it leads to a QR code for a telegram group that just has the date posted. about 400 members"*** (and another reply referenced a Google-indexed YouTube video).
   - `@codex.aeternum` `7715543613190442262` (`Dec 4`) & `7716144980326124822` (`Dec 6`): commenter noted ***"1 knockoff white. 2 dec 10."*** and ***"lnockoff white, 2 dec 10 invites"***.
   - `@initium.aeternum` `7716279711319477543` (`2026-12-06T19:46:18Z`): *"so december 10 or january 1st??"*
   - `@arcana.aeternum` `7715439498275982622` (`2026-12-04T13:25:58Z`): *"heres the one I follow.. 😎 been. getting copycats"*.
   - Note on *"silver"* comments: several commenters on `@arcana.aeternum` refer to the black crinkled envelope as *"silver"* due to spotlight sheen — distinct from the reported `"knockoff white"` envelope.
   - Because all `51` probed `.aeternum` variants were negative, the Dec 10 page likely uses a **non-`.aeternum` handle**; direct in-app TikTok search (login-gated / dynamic JS) remains needed to capture its exact `@handle`.

---

## 6. Reproducibility & File Integrity Manifest (`128` SHA-256 Hashes)

- **PNG metadata hygiene:** Every committed `.png` below was stripped strictly to critical PNG chunks **`['IDAT', 'IEND', 'IHDR']`** (zero `tEXt`, `iTXt`, `zTXt`, `eXIf`, `pHYs`, XMP, host paths, or local-clock timestamps).
- **Media hygiene:** All `110` downloaded `.mp4` files stay strictly inside gitignored `ignored/swarm-tiktok/`; their exact filenames, byte sizes, and SHA-256 checksums (`110` hashes) are recorded in [`gates_video_inventory_2026-12-06.json`](gates_video_inventory_2026-12-06.json).

### Committed Files (`Evidence/2026-12-06_gates-and-transmissions/`, `6` hashed assets + this `README.md`)

| File | Bytes | SHA-256 | Notes |
| --- | ---: | --- | --- |
| [`three_gates_envelope_cards.png`](three_gates_envelope_cards.png) | `729,628` | `fc618dc5a756c19ef2bba810eb376cef24a4657f48ede4ccb864906750ae9aed` | Minimal interior card crops (`8pm` cursive vs. black/red/gold `6PM` typewriter); chunks `['IDAT','IEND','IHDR']` |
| [`arcana_all_19_transmissions_strip.png`](arcana_all_19_transmissions_strip.png) | `630,330` | `447bad0d7dc4a9f9b11a642dab9c5efc56038004e62e7310d810e908006c0989` | Watermark-masked lower-band averages for all 19 `@arcana.aeternum` Base64 uploads (`15 × 7A-17`, `4 × 7A-14`); chunks `['IDAT','IEND','IHDR']` |
| [`isolated_gold_mask_arc28_minus_ini32.png`](isolated_gold_mask_arc28_minus_ini32.png) | `434,332` | `ee301b6114b15e42d67c5182009dad7c204d2b557e5f8e164df3cfaf61ab7c31` | 36-frame `4.5× max(arc#28 − ini#32, 0)` diff portrait + negative control; chunks `['IDAT','IEND','IHDR']` |
| [`three_gates_spectrogram_comparison.png`](three_gates_spectrogram_comparison.png) | `3,538,739` | `7e2e529c3d294039adfd2d20c2e81bef1b0da54ce85e891faada8cca497cb71e` | 4-panel STFT (`1–13.5 kHz`): `initium #01`, `codex #01`, `arcana #07` (bare SFX) vs. `arcana #01` (Spec v2); chunks `['IDAT','IEND','IHDR']` |
| [`gates_video_inventory_2026-12-06.json`](gates_video_inventory_2026-12-06.json) | `105,836` | `a051b23af1d9a434823a65c47396d747023c37e2f2b222c08d0e3816bb1780dd` | Complete `110 / 110` video catalog with URLs, UTC timestamps, captions, `vid:` tags, era labels, sizes & **110 `.mp4` SHA-256 hashes** |
| [`copycat_probe_2026-12-06.json`](copycat_probe_2026-12-06.json) | `6,698` | `3922f05286da79fc0b8a92ea636ae2f45de4412e7478856dbf2da3c15f80b675` | Sanitized `51`-handle passive probe (`0` PII / redacted phone) + anonymized `COMMUNITY-REPORTED` comment leads |

### Key Raw Captures Kept Locally (`ignored/swarm-tiktok/`, gitignored — `12` metadata files + `110` `.mp4` files inside `gates_video_inventory_2026-12-06.json`)

| Local Raw File | Bytes | SHA-256 |
| --- | ---: | --- |
| `ignored/swarm-tiktok/arcana.aeternum_profile.html` | `385,967` | `2c853bbc42d9c9674fc12c33476f08753c14464b963ce6b5d1fdcb82cdf835ba` |
| `ignored/swarm-tiktok/initium.aeternum_profile.html` | `383,516` | `faa6ec9727154b1f5c64ce5d37eb282475fc48ca8c56aa219d3f894ab165e01c` |
| `ignored/swarm-tiktok/codex.aeternum_profile.html` | `383,337` | `f20ebbe4bb6fa9ed7f8b78aed01664c93c205537c91714963cc5c923991a98f9` |
| `ignored/swarm-tiktok/arcana.aeternum_flat.jsonl` | `133,886` | `7c3cecbc7f1815a804581cbd8af5c6feaea4e61923357982b73a49df77fae3cf` |
| `ignored/swarm-tiktok/arcana_7716288732235681038.json` | `9,460` | `91065a2a24127f40502d0f4e1d913471a4e9f41eb47a684da74aeec99f9ec9a5` |
| `ignored/swarm-tiktok/initium.aeternum_flat.jsonl` | `105,981` | `e18797b7d5e563c09ca08046e8887284bfe3cc7148e1847f0dc9b980e854533c` |
| `ignored/swarm-tiktok/codex.aeternum_flat.jsonl` | `81,059` | `c69895e3258fe679816e0bb78a0f9042591dcc1bdd74c81f46447420093f4296` |
| `ignored/swarm-tiktok/arcana_comments_scan.json` | `8,165` | `eef2584f38077619aab153554f7e84cd733583009ba355b861e533eb4c0bce9b` |
| `ignored/swarm-tiktok/initium.aeternum_comments_scan.json` | `1,501` | `f9a3e7633cdfef12959c38c81581f69faaba5309d5cbb38d8ff15e7073f2d653` |
| `ignored/swarm-tiktok/codex.aeternum_comments_scan.json` | `2,154` | `a8dcccaa14fa57d76e53fa2b6decb1b04404ced408f8bed939a84650f17dad3c` |
| `ignored/swarm-tiktok/copycat_comments_deep.json` | `4,784` | `c37384ed4ac9cdba8d1fd0feb6f0bda87668b49590371f1d20844a13bc658873` |
| `ignored/swarm-tiktok/copycat_probe.json` | `4,454` | `717ace324ff7ef75ce3e4907db8842730965ec3e216fd4f7919b38a091aae6bb` |

*Total recorded SHA-256 hashes:* **`128`** (`6` committed assets + `12` local metadata captures + `110` downloaded `.mp4` files).
