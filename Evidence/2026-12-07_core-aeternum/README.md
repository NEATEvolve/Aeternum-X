# TikTok Fourth Account (`@core.aeternum`), Active Stories & Four-Video Delta Audit (2026-12-07)

**Capture window:** `2026-12-07T10:06:17Z` – `2026-12-07T10:13:41Z` (plus three user-supplied screenshots captured `~2026-12-07T10:03Z–10:08Z`; all timestamps strictly UTC)  
**Scope:** Passive audit of newly followed 4th TikTok account **`@core.aeternum`** (`Core.Aeternum`), 4-account network delta against the `2026-12-06T20:22:21Z` baseline ([`2026-12-06_gates-and-transmissions`](../2026-12-06_gates-and-transmissions/README.md)), public active Stories and Repost lists across all 4 accounts, quantitative avatar/emblem matching, full visual + `128 kb/s MP3` zero-SBR spectrogram forensic audit of all **4 new videos** (`3` `@arcana.aeternum` + `1` `@initium.aeternum`; cumulative corpus now **`114` audited videos**), and passive scan of `187` top public comments.  
**Access & ethics note:** Passive unauthenticated OSINT only (`HTTP GET` to public profile HTML and unauthenticated public TikTok JSON endpoints plus `yt-dlp 2025.10.22`). **Zero** DMs, comments, signups, payments, CAPTCHA solves, or login-wall bypasses. One transient `yt-dlp` webpage extraction error on `@initium.aeternum` `7716311872667913511` resolved on a single clean retry. Raw `.mp4`/`.mp3`, full story images, HTML captures, and raw JSON dumps remain strictly local inside gitignored `ignored/swarm-core/`.

---

## Executive Summary

| Finding | Verdict | Tag |
| --- | --- | --- |
| **1. `@core.aeternum` account origin & rename** | Numeric UID **`7704291364914086926`** created **`2026-11-04T12:25:33Z`** (`uid >> 32 = 2026-11-04T12:25:17Z`, **18 days older than `@arcana.aeternum`**). **Renamed on `2026-12-06`**: `nickNameModifyTime = 2026-12-06T17:49:20Z` and `uniqueIdModifyTime = 2026-12-06T17:49:44Z` — **`+54 m 57 s`** after `@arcana.aeternum` posted `"the council is formed"` (`16:54:23Z`). Holds **`32,380` followers** (largest account in the network), **`62,903` cumulative hearts** (`1.9426` likes/follower vs. `3.60–5.59` on the three original gates), **`0` public videos** (prior catalog wiped or privated), `bioLink: null`, and bio stating **`"The page is officially owned by the Aeternum now."`** tagging `@Arcana.Aeternum`, `@Initium.Aeternum`, and `@Codex.Aeternum`. Uses avatar CDN bucket **`tos-useast8-avt-0068-tx2`** (matching `@arcana.aeternum`, distinct from `@initium`/`@codex`'s `tos-maliva-avt-0068`). | `VERIFIED` |
| **2. Asymmetric 4-account follow graph** | **Not yet a mutual 4-way clique.** `@arcana.aeternum` moved `followingCount: 2 -> 3` and `friendCount: 2 -> 3` (between `2026-12-06T20:22:21Z` and `2026-12-07T10:03Z`), and its Following modal explicitly displays **`Core.Aeternum`**, **`Initium.Aeternum`**, and **`Codex.Aeternum`**. `@core.aeternum` has `followingCount: 3` (`followingVisibility: 2`, hidden list) and **`friendCount: 1`** (mutual only with `@arcana.aeternum`). **`@initium.aeternum` (`2 / 2`) and `@codex.aeternum` (`2 / 2`) have NOT followed `@core.aeternum` back** as of `10:06:22Z`. | `VERIFIED` |
| **3. Active Stories & Reposts (`@core`, `@arcana`, `@initium`)** | `@core.aeternum` posted active Story **`7716250889656405262`** at **`2026-12-06T17:54:35Z`** (`+4 m 51 s` after its handle rename; `782` plays, `6` likes). Its gold QR code decodes cleanly to **`https://t.me/aeternumsecret`** (zero referral/tracking parameters) with the **bit-for-bit identical `33×33` QR module matrix** (`SHA-256: 3b2611bf...076c7316`) across all 7 tested sources (`@core`, `@arcana`, and `@initium` live Stories, user screenshot, committed crop, `t17_qr_card_35s.png`, and the archived Dec 4 `JOIN` Highlight). `@core.aeternum`'s public repost tab holds exactly **`3` reposts** (`hasMore: false`) — the single latest upload on each of the three original gates at `~17:50Z` on Dec 6. | `VERIFIED` |
| **4. Emblem match to `t.me/aeternumsecret` & T17 QR card** | `@core.aeternum`'s `1080×1080` avatar (solid brushed-gold triangle inside gold laurel wreath on black) quantitatively matches `t.me/aeternumsecret`'s channel avatar (**`RGB NCC = 0.95813`**, `MAE = 8.68/255`) and `t17_qr_card_35s.png`'s top emblem (**`gold-mask gray NCC = 0.90518`**, `gray NCC = 0.86539` with spotlight beam) vs. negative control against `@codex.aeternum`'s gold wax seal (`RGB NCC = 0.33224`). | `VERIFIED` |
| **5. Prior 51-handle probe check** | **`@core.aeternum` was NOT included** in `2026-12-06`'s `copycat_probe_2026-12-06.json` (`0 / 51` handles matched `@core.aeternum` or contained `"core"`). Its absence from that probe reflects handle selection (Latin-root wordlist), not non-existence — `@core.aeternum` had already been renamed **2 h 35 m earlier** (`17:49:44Z`). | `VERIFIED` |
| **6. Missing `[TRANSMISSION // 7A-15]` DISCOVERED (out of order!)** | Previously absent (`0 / 110`) on Dec 6, **`[TRANSMISSION // 7A-15]`** debuted in **two new `@arcana.aeternum` uploads** — `#02` `7716317328329182494` (`2026-12-06T22:12:27Z`) and `#01` `7716420027846544671` (`2026-12-07T04:50:59Z`), with **`NCC = 0.994089`** across clips. Concatenated 3-line Base64 (`120` chars, exact round-trip) decodes to: **`"They do not want you to discover the Gate, for beyond it lies the spark of a revolution."`** Both clips mark **Stage 11**, reverting to **Era-1 bare paper-slide SFX** (zero spectrogram) and **dropping the gold-masked figure overlay** (first time absent since Nov 27). **`[TRANSMISSION // 7A-16]` remains absent (`0 / 114`).** | `VERIFIED` |
| **7. Other new uploads (`@arcana #03` & `@initium #01`)** | `@arcana.aeternum #03` (`7716303154966498590`, `2026-12-06T21:17:25Z`, `"Accept and you shall seek the unseen."`) is the **4th Era 3 Spectrogram v2** video (`r_wf_qz = 0.998254`, `r_spec2d_qz = 0.956043`, gold mask present, zero Base64). `@initium.aeternum #01` (`7716311872667913511`, `2026-12-06T21:51:05Z`) is a standard red-envelope repost with bare SFX (`r = 0.890916` vs. prior `@initium` baseline), zero hidden layers. **No Spectrogram v3 detected.** | `VERIFIED` |
| **8. Pre-rename identity of `@core.aeternum`** | The 32.4K-follower account's previous handle and prior content before `2026-12-06T17:49:44Z` cannot be recovered from TikTok's current live profile JSON (`0` remaining public videos, `0` pre-campaign reposts). Whether it was an acquired/rebranded creator page, a pre-existing operator asset, or a former copycat remains open from TikTok profile data alone. | `UNVERIFIED` *(prior identity)* |

---

## 1. Archived User-Supplied Screenshots (`VERIFIED`)

All three user-supplied screenshots were inspected visually prior to archiving and confirmed to contain **zero viewer handles, local clocks, OS status bars, browser chrome, or PII**. Every committed PNG contains strictly critical chunks `['IDAT', 'IEND', 'IHDR']` with verified CRC-32 checksums (`0` ancillary chunks).

### 1a. `@arcana.aeternum` Following Modal (`~2026-12-07T10:03Z`)

![@arcana.aeternum TikTok Following modal listing Core.Aeternum, Initium.Aeternum, and Codex.Aeternum](01_arcana_following_core_aeternum.png)

- **File:** [`01_arcana_following_core_aeternum.png`](01_arcana_following_core_aeternum.png) (`802×706`, `76,780` bytes, `SHA-256: 9094d7f061a9701de8818ac515c275b30c25c899ce160b8b06adfa64078caef8` — identical to raw upload; source already contained only `IHDR`, 20× `IDAT`, `IEND`).
- **Observed content:** Dark-mode modal header `Following 3` (active) | `Followers 21.3K` | `Suggested`, listing `Core.Aeternum` (`core.aeternum`, gold pyramid + gold laurel-wreath avatar), `Initium.Aeternum` (`initium.aeternum`, red wax-seal avatar), and `Codex.Aeternum` (`codex.aeternum`, gold wax-seal avatar), each with an unfollowed `Follow` button.

### 1b. `@core.aeternum` Profile Header (`~2026-12-07T10:05Z`)

![@core.aeternum dark-mode profile header showing 3 Following, 32.4K Followers, 62.9K Likes, active cyan Story ring, and ownership bio](02_core_aeternum_profile_header.png)

- **File:** [`02_core_aeternum_profile_header.png`](02_core_aeternum_profile_header.png) (`1024×367`, `130,760` bytes, `SHA-256: 45b979510adeee7f54a68a579728339a8224c0f9531baff8fd7287feffe42480` — identical to raw upload; source already contained only `IHDR`, 33× `IDAT`, `IEND`).
- **Observed content:** Active cyan Story ring around gold pyramid + laurel-wreath avatar; `Core.Aeternum | core.aeternum`; `3 Following`, `32.4K Followers`, `62.9K Likes`; verbatim bio:
  ```text
  The page is officially owned by the Aeternum now.
  @Arcana.Aeternum
  @Initium.Aeternum
  @Codex.Aeternum
  ```
  *(Note: TikTok's JSON `signature` field retains single trailing spaces after `@Arcana.Aeternum ` and `@Initium.Aeternum `.)*

### 1c. `@core.aeternum` Active Story — Upper QR & Copy Crop (`~2026-12-07T10:08Z`)

![Upper crop of @core.aeternum active Story showing Core.Aeternum · 16h ago, gold QR code, and official Aeternum Channel notice](03_core_aeternum_story_qr_header.png)

- **Copyright & OPSEC note:** The bottom third of the raw Story screenshot (`ignored/swarm-core/03_core_aeternum_story_raw.jpg`, `588×1024`, `86,247` bytes, `SHA-256: f2a1012ff14b65d476c2c05df3e8352e3471f8296e17b2c0faea98840a542ccb`) contains the gold-masked crowd / pyramid / 4-coil concentric spiral-mask scene previously community-attributed to uninvolved third-party artist **`@aras4rt`** (*"Secrets of Giza"* — see [`2026-12-06_asset-provenance`](../2026-12-06_asset-provenance/README.md)). Only the **upper `588×720` crop** (`y = 0..719`, stopping strictly above the pyramid apex at `y = 720`, `x = 421–427`; right-column max luminance on row `719` is `10/255`) is committed as [`03_core_aeternum_story_qr_header.png`](03_core_aeternum_story_qr_header.png) (`206,990` bytes, `SHA-256: 8bd23c9fc337bffb304b569c678daa1dcf9f84d294b1d9452b2b971b79eacde5`).
- **Relative age cross-check:** The header label `Core.Aeternum · 16h ago` relative to capture time `~2026-12-07T10:08Z` places the Story upload within `2026-12-06T17:09Z–18:08Z` — directly confirmed by TikTok's public Story API `createTime = 1796579675` (**`2026-12-06T17:54:35Z`**, `16 h 13 m` before `10:08Z`).

---

## 2. Four-Account Live Profile Audit & Delta Since `2026-12-06T20:22:21Z` (`VERIFIED`)

Fetched via single passive `GET https://www.tiktok.com/@<handle>` at **`2026-12-07T10:06:17Z–10:06:22Z`** (`HTTP 200`, `webapp.user-detail`, `statusCode: 0`). Exact unrounded counts from `statsV2` (deltas computed against `2026-12-06T20:22:21Z`, `~13 h 44 m` elapsed):

| Field | `@core.aeternum` *(NEW 4th)* | `@arcana.aeternum` *(Black)* | `@initium.aeternum` *(Red)* | `@codex.aeternum` *(Gold)* |
| --- | --- | --- | --- | --- |
| **Fetch Time (UTC)** | `2026-12-07T10:06:17Z` | `2026-12-07T10:06:18Z` | `2026-12-07T10:06:20Z` | `2026-12-07T10:06:22Z` |
| **Nickname** | `Core.Aeternum` | `Arcana.Aeternum` | `Initium.Aeternum` | `Codex.Aeternum` |
| **Numeric User ID (`uid`)** | **`7704291364914086926`** | `7711064258562081805` | `7666949009932157985` | `7713293957245273090` |
| **Snowflake `uid >> 32` (UTC)** | **`2026-11-04T12:25:17Z`** | `2026-11-22T18:27:34Z` | `2026-07-26T21:17:52Z` | `2026-11-28T18:39:56Z` |
| **Profile `createTime` (UTC)** | **`2026-11-04T12:25:33Z`** *(+16 s)* | `2026-11-22T18:27:45Z` *(+11 s)* | `2026-11-28T19:50:21Z` *(+125 d)* | `2026-11-28T18:40:26Z` *(+30 s)* |
| **`nickNameModifyTime` (UTC)** | **`2026-12-06T17:49:20Z`** | `2026-11-22T18:28:18Z` | `2026-11-28T19:50:56Z` | `2026-11-28T18:40:43Z` |
| **`uniqueIdModifyTime` (UTC)** | **`2026-12-06T17:49:44Z`** | `0` *(never changed)* | `2026-11-28T19:50:54Z` | `2026-11-28T18:40:45Z` |
| **Verified / Private** | `false` / `false` | `false` / `false` | `false` / `false` | `false` / `false` |
| **Avatar CDN Bucket** | **`tos-useast8-avt-0068-tx2`** *(US)* | `tos-useast8-avt-0068-tx2` *(US)* | `tos-maliva-avt-0068` *(global)* | `tos-maliva-avt-0068` *(global)* |
| **Avatar Dimensions** | `1080×1080` (`75,390` B) | `1015×1015` (`127,155` B) | `991×991` (`80,752` B) | `908×908` (`117,675` B) |
| **Followers (`statsV2`)** | **`32,380`** *(rounded `32.4K`)* | **`21,255`** *(**`+661`**, `21.3K`)* | **`18,099`** *(**`+3,239`**, `18.1K`)* | **`4,495`** *(**`+448`**)* |
| **Following (`statsV2`)** | **`3`** | **`3`** *(**`+1`**)* | `2` *(`0`)* | `2` *(`0`)* |
| **`friendCount` (`statsV2`)** | **`1`** | **`3`** *(**`+1`**)* | `2` *(`0`)* | `2` *(`0`)* |
| **`followingVisibility`** | **`2`** *(private/hidden)* | `1` *(public)* | `1` *(public)* | `1` *(public)* |
| **Hearts (`statsV2`)** | **`62,903`** *(rounded `62.9K`)* | **`109,109`** *(**`+3,773`**)* | **`101,233`** *(**`+24,784`**)* | **`16,160`** *(**`+1,869`**)* |
| **Likes / Follower Ratio** | **`1.9426`** *(low outlier)* | `5.1333` *(prev `5.1149`)* | `5.5933` *(prev `5.1446`)* | `3.5951` *(prev `3.5313`)* |
| **Public Videos (`statsV2`)** | **`0`** *(wiped/privated)* | **`49`** *(**`+3`**)* | **`37`** *(**`+1`**)* | `28` *(`0`)* |
| **Active Story (`UserStoryStatus`)** | **`1`** *(`2026-12-06T17:54:35Z`)* | **`1`** *(`2026-12-06T11:07:00Z`)* | **`1`** *(`2026-12-06T17:39:14Z`)* | `0` *(none)* |
| **Public Reposts (`hasMore: false`)** | **`3`** *(1 per gate)* | `0` | `0` | **`5`** *(3 arcana, 2 initium)* |
| **`bioLink`** | `null` | `null` | `null` | `null` |
| **Bio Changed Since Dec 6?** | New (`"The page is officially..."`) | **No** *(unchanged verbatim)* | **No** *(empty `""`)* | **No** *(empty `""`)* |

- **Combined 4-account total (raw follower sum, overlap unknown):** **`76,229` followers** (`43,849` across the original 3 gates, up **`+4,348`** in `13.7 h`, driven primarily by `@initium.aeternum` `7716279711319477543` surging to `137,600` views), **`289,405` hearts**, **`114` live videos**.
- **Exact follow-graph deduction (`VERIFIED`):**
  - `@arcana.aeternum` follows `3` accounts — explicitly shown as `@core.aeternum`, `@initium.aeternum`, and `@codex.aeternum` in `01_arcana_following_core_aeternum.png` — and reports `friendCount: 3`, proving **all three follow `@arcana.aeternum` back**.
  - `@initium.aeternum` (`followingCount: 2, friendCount: 2`) and `@codex.aeternum` (`followingCount: 2, friendCount: 2`) are **unchanged** from Dec 6 and have **not** yet followed `@core.aeternum`.
  - `@core.aeternum` reports `followingCount: 3` (`followingVisibility: 2`, hidden list) and **`friendCount: 1`** — mathematically consistent with following all three gates listed in its bio (`@Arcana.Aeternum`, `@Initium.Aeternum`, `@Codex.Aeternum`) while holding a mutual edge **only with `@arcana.aeternum`**.
- **Key anomaly — `@core.aeternum`'s `1.9426` likes-to-follower ratio & `0` videos (`VERIFIED` metrics; cause `UNVERIFIED`):**
  - While the three original gates display `3.60–5.59` likes per follower (typical of viral 3D-clip repost funnels), `@core.aeternum` holds `32,380` followers with only `62,903` retained lifetime hearts (`1.9426` ratio) and `0` public videos (`yt-dlp --flat-playlist` returned `0` entries). Combined with its `2026-11-04T12:25:33Z` creation date (`18 d` before `@arcana.aeternum`), `2026-12-06T17:49:20Z–17:49:44Z` rename timestamps, and bio text `"The page is officially owned by the Aeternum now."`, the metadata confirms this is a **32-day-old pre-existing account repurposed/rebranded on Dec 6**. Note that its avatar lives in TikTok's **`tos-useast8-avt-0068-tx2`** US bucket (same bucket as `@arcana.aeternum`), indicating either the account was already US-homed or its new avatar was uploaded into that shard.
- **Prior Dec 6 copycat probe audit (`VERIFIED`):** Checking all `51` handles (`39` not-found + `12` pre-campaign) in [`copycat_probe_2026-12-06.json`](../2026-12-06_gates-and-transmissions/copycat_probe_2026-12-06.json) confirms **`@core.aeternum` was NOT checked** (`0` entries contain `"core"`).

### Synchronized Rebrand & Activity Timeline (`2026-12-06` – `2026-12-07`, `VERIFIED` UTC)

| Timestamp (UTC) | Account | Event |
| --- | --- | --- |
| `2026-11-04T12:25:17Z` | `@core.aeternum` *(prior handle)* | Snowflake `uid >> 32` (`7704291364914086926`); `createTime` **`12:25:33Z`** (`+16 s`) — **18 d 6 h** before `@arcana.aeternum` |
| `2026-12-06T11:07:00Z` | `@arcana.aeternum` | Posted active Story `7716145612302929166` (QR card -> `t.me/aeternumsecret`; *Mystery in the Dark*) |
| `2026-12-06T11:14:57Z` | `@arcana.aeternum` | Uploaded `7716147652441804063` (*Dog1*, Era 3 Spectrogram v2 debut) |
| `2026-12-06T16:32:36Z` | `@codex.aeternum` | Uploaded `7716229799215107350` (`"Accept or regret."`) — later reposted by `@core.aeternum` |
| `2026-12-06T16:54:23Z` | `@arcana.aeternum` | Uploaded `7716235378859969823` (`"Accept or Regret the council is formed..."`, Spec v2) — later reposted by `@core.aeternum` |
| `2026-12-06T17:25:41Z` | `@initium.aeternum` | Uploaded `7716243478321122599` (`"Accept or Regret."`) — later reposted by `@core.aeternum` |
| `2026-12-06T17:39:14Z` | `@initium.aeternum` | Posted active Story `7716246970230263073` (same QR card -> `t.me/aeternumsecret`; *Warm Static*) |
| **`2026-12-06T17:49:20Z`** | **`@core.aeternum`** | **Nickname changed to `Core.Aeternum`** (`nickNameModifyTime = 1796579360`, `+54 m 57 s` after `"council is formed"`, `+10 m 06 s` after `@initium` Story) |
| **`2026-12-06T17:49:44Z`** | **`@core.aeternum`** | **Handle changed to `core.aeternum`** (`uniqueIdModifyTime = 1796579384`, `+24 s` later) |
| **`2026-12-06T17:54:35Z`** | **`@core.aeternum`** | **Posted active Story `7716250889656405262`** (`+4 m 51 s` after rename; same QR card -> `t.me/aeternumsecret`; *Mirror Under Still Water*) |
| `2026-12-06T19:46:18Z` | `@initium.aeternum` | Uploaded `7716279711319477543` (`137,600` views by Dec 7 `10:06Z` — **not** reposted by `@core.aeternum`, bracketing `@core`'s reposts to `~17:49–19:46Z`) |
| `2026-12-06T20:21:27Z` | `@arcana.aeternum` | Uploaded `7716288732235681038` (3rd Era 3 Spec v2) |
| `2026-12-06T20:22:21Z` | *Baseline snapshot* | `@arcana.aeternum` still had **`followingCount: 2, friendCount: 2`** (proving `@arcana` followed `@core.aeternum` **after** `20:22:21Z`!) |
| `2026-12-06T21:17:25Z` | `@arcana.aeternum` | Uploaded `#03` `7716303154966498590` (`"Accept and you shall seek the unseen."`, **4th Era 3 Spec v2**) |
| `2026-12-06T21:51:05Z` | `@initium.aeternum` | Uploaded `#01` `7716311872667913511` (`"Accept or Regret."`, red envelope bare SFX) |
| **`2026-12-06T22:12:27Z`** | **`@arcana.aeternum`** | Uploaded `#02` `7716317328329182494` — **Stage 11 debut: `[TRANSMISSION // 7A-15]`, bare SFX, no gold mask** |
| **`2026-12-07T04:50:59Z`** | **`@arcana.aeternum`** | Uploaded `#01` `7716420027846544671` — **2nd `[TRANSMISSION // 7A-15]`, bare SFX, no gold mask** |
| `2026-12-07T10:03–10:06Z` | `@arcana.aeternum` | Confirmed **`followingCount: 3, friendCount: 3`** following `@core.aeternum` |

---

## 3. Quantitative Avatar Emblem Comparison (`VERIFIED`)

![Quantitative comparison of @core.aeternum avatar against t.me/aeternumsecret channel avatar and T17 QR card emblem](04_avatar_emblem_comparison.png)

All 4 downloaded profile avatars (`ignored/swarm-core/<handle>_avatar.jpg`) contain bare JFIF headers with **zero EXIF/XMP/IPTC metadata** (`exif = 0`). The non-black brushed-gold pyramid + laurel-wreath bounding box in `@core.aeternum`'s `1080×1080` avatar (`x = [193, 908), y = [256, 884) -> 715×628`, aspect `1.139`) was matched via multi-scale `cv2.matchTemplate(TM_CCOEFF_NORMED)`:

| Comparison Pair | Matched Size | Scale | Gray NCC | RGB NCC | Gold-Mask Gray NCC | H-Flip Control NCC\* | MAE (`/255`) | Notes |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `@core.aeternum` vs. **`02_core_aeternum_profile_header.png`** *(self positive ctrl)* | `136×119` | `0.1900` | `0.97426` | **`0.97559`** | `0.91220` | `0.95567` | `5.78` | Same avatar rendered in UI |
| `@core.aeternum` vs. **`t.me/aeternumsecret`** *(`05_channel_info_description.png`)* | `70×61` | `0.0975` | **`0.95863`** | **`0.95813`** | **`0.88185`** | `0.93894` | `8.68` | Same master artwork (`chroma R−B NCC = 0.94990`) |
| `@core.aeternum` vs. **`t17_qr_card_35s.png` emblem** *(video QR outro)* | `130×114` | `0.1820` | **`0.86539`** | `0.84786` | **`0.90518`** | `0.80425` | `32.07` | Same master artwork under vertical white spotlight beam (`chroma R−B = 0.81240`) |
| `@core.aeternum` vs. **`@codex.aeternum` gold wax seal** *(negative ctrl)* | `256×256` | — | — | **`0.33224`** | — | — | — | Distinct gold-on-black emblem |

*\*Because the laurel wreath is nearly bilaterally symmetric, horizontal-flip scores remain high; crucially, the unflipped orientation beats the flipped control in every single comparison (`+0.0192` on `t.me/aeternumsecret`, `+0.0436` on `t17_qr_card_35s.png`), confirming matching left-slope golden specular highlight orientation and matching individual leaf curvature.*

---

## 4. Public Active Stories, Bit-Identical QR Matrix & Repost Lists (`VERIFIED`)

Passive unauthenticated `GET https://www.tiktok.com/api/story/item_list/?aid=1988&authorId=<uid>&count=10&cursor=0` returned `HTTP 200` (`statusCode: 0`) for all four accounts (whereas `https://www.tiktok.com/@<handle>/story` redirects unauthenticated browsers to `/foryou`). **Three of four accounts currently host the exact same QR-card + pyramid-scene Story graphic** with different TikTok library ambient songs:

| Account | Story ID | Upload (UTC) | Plays / Likes / Shares | Music Track *(library, non-original)* | Raw API Image Size & EXIF Sub-IFD | Card NCC vs. `@core` | Decoded QR URL |
| --- | --- | --- | --- | --- | --- | ---: | --- |
| **`@core.aeternum`** | `7716250889656405262` | **`2026-12-06T17:54:35Z`** | `782` / `6` / `0` | *Mirror Under Still Water* — Nell Rooke (`7709162063511472138`, `64 s`) | `1440×2560` (`383,265` B; `ColorSpace=1, 1440×2560`) | `1.000000` *(ref)* | **`https://t.me/aeternumsecret`** |
| **`@initium.aeternum`** | `7716246970230263073` | **`2026-12-06T17:39:14Z`** | `5,259` / `51` / `7` | *Warm Static* — SYMØ & Øneheart Brasil (`7708834592850315270`, `99 s`) | `720×1280` (`294,384` B; no EXIF) | **`0.978681`** | **`https://t.me/aeternumsecret`** |
| **`@arcana.aeternum`** | `7716145612302929166` | **`2026-12-06T11:07:00Z`** | `2,263` / `20` / `1` | *Mystery in the Dark* — Ash Holt (`7601169468647393322`, `188 s`) | `1080×1920` (`249,439` B; `ColorSpace=1, 1080×1920`) | **`0.953950`** | **`https://t.me/aeternumsecret`** |
| **`@codex.aeternum`** | *(none)* | — | — | — | `TotalCount: 0` | — | — |

- **Bit-identical `33×33` QR module matrix (`Version 4`, `VERIFIED`):** Thresholding inverted grayscale (`THRESH_BINARY_INV + THRESH_OTSU`) with `cv2.QRCodeDetector.detectAndDecode()` decoded **`https://t.me/aeternumsecret`** (zero query parameters, redirects, or typosquatting) with the **exact same `33×33` binary module matrix** (`SHA-256: 3b2611bf4a0be5b55d248eed2c136e91c5d1bc978bda009bda0ae01c076c7316`) across all **7 sources**:
  1. `ignored/swarm-core/03_core_aeternum_story_raw.jpg` (user screenshot, `588×1024`; card NCC vs. `@core` API = **`0.976135`**)
  2. `03_core_aeternum_story_qr_header.png` (committed crop, `588×720`)
  3. `ignored/swarm-core/core.aeternum_story0_img0.jpg` (`1440×2560`)
  4. `ignored/swarm-core/arcana.aeternum_story0_img0.jpg` (`1080×1920`)
  5. `ignored/swarm-core/initium.aeternum_story0_img0.jpg` (`720×1280`)
  6. `Evidence/2026-12-06_three-video-comparison/t17_qr_card_35s.png` (`576×1024`, monospace video outro card)
  7. `ignored/swarm-provenance/reddit_1yd01ql_qr_highlight.png` (`1179×2556`, archived Dec 4 `JOIN` Highlight screenshot `xt0ixektem5i1.png`; card NCC vs. `@core` API = **`0.958451`**)
- **Shared copywriting fingerprints (`VERIFIED`):** Every Story graphic and `t17_qr_card_35s.png` share the exact same wording — including the **missing Oxford comma** after `announcements` (`"for Society transmissions, announcements and upcoming events."`) and the **missing trailing period** after `channel` (`"All official communications originate from this channel"`). Typography differs only between the Story/Highlight template (serif headline & body, gold double border, no laurel emblem, bottom pyramid scene) and the `t17_qr_card_35s.png` video outro (uppercase monospace headline, single thin border, laurel emblem under spotlight, no bottom pyramid scene).
- **Note on EXIF parity (`VERIFIED`):** Both `@core.aeternum` (`1440×2560`) and `@arcana.aeternum` (`1080×1920`) Story JPEGs carry the same minimal Exif sub-IFD structure (`ExifOffset: 26`, `ColorSpace: 1`, `ExifImageWidth`, `ExifImageHeight`), whereas `@initium.aeternum` (`720×1280`) has no EXIF tags.
- **Public Repost lists (`api/repost/item_list`, `HTTP 200`, `hasMore: false`, `VERIFIED`):**
  - **`@core.aeternum` (`3` items, zero pre-rename creator reposts):**
    1. `@codex.aeternum` `7716229799215107350` (`2026-12-06T16:32:36Z`, `"Accept or regret."`)
    2. `@initium.aeternum` `7716243478321122599` (`2026-12-06T17:25:41Z`, `"Accept or Regret."`)
    3. `@arcana.aeternum` `7716235378859969823` (`2026-12-06T16:54:23Z`, `"Accept or Regret the council is formed. Checkout the highlight and join to stay updated."`)
  - **`@arcana.aeternum` (`0` items)** and **`@initium.aeternum` (`0` items)**.
  - **`@codex.aeternum` (`5` items):** 3 `@arcana.aeternum` uploads (`7715814694346362126`, `7714419640134389023`, `7713641125629709599`) and 2 `@initium.aeternum` uploads (`7716175877087776039`, `7713586831962475809`). *(None from `@core.aeternum`.)*
  - *Playlists (`api/user/playlist`):* Empty (`hasMore: false`) on all 4 accounts.

---

## 5. Full Forensic Audit of the 4 New Videos & Discovery of `[TRANSMISSION // 7A-15]` (`VERIFIED`)

Four new videos were published across the network since `2026-12-06T20:22:21Z` (`@core.aeternum`: `0`; `@arcana.aeternum`: `+3` [`46 -> 49`]; `@initium.aeternum`: `+1` [`36 -> 37`]; `@codex.aeternum`: `0` [`28`]). Both clean MP4 containers and `music.playUrl` (`128 kb/s MP3`, `44.1 kHz` stereo) were downloaded and audited for all 4 clips:

| Account & Index | TikTok ID | Upload (UTC) | Duration / Res | Caption (Verbatim) | Views / Likes / Cmts | `vid:` Tag *(shard)* | Envelope Card | Gold Mask (`t=3–9 s`) | Base64 (`y=78.5–89.5%`) | QR | Audio Era (`128k MP3`) |
| --- | --- | --- | --- | --- | --- | --- | --- | :---: | :---: | :---: | --- |
| **`@arcana #01`** | [`7716420027846544671`](https://www.tiktok.com/@arcana.aeternum/video/7716420027846544671) | `2026-12-07T04:50:59Z` | `29.133 s` (`720×1280`) | `Accept or Regret the choice is yours.` | `6,101` / `305` / `33` | `v15044gf...8kvk0` | Black, `6PM GMT` | **NO** (`NCC=0.0316`) | **`7A-15`** | None | **Bare SFX** (`r=0.9376`) |
| **`@arcana #02`** | [`7716317328329182494`](https://www.tiktok.com/@arcana.aeternum/video/7716317328329182494) | `2026-12-06T22:12:27Z` | `29.133 s` (`720×1280`) | `Accept or regret the choice is yours.` | `1,068` / `40` / `15` | `v15044gf...n18hg` | Black, `6PM GMT` | **NO** (`NCC=0.1150`) | **`7A-15` (debut)** | None | **Bare SFX** (`r=0.9666`) |
| **`@arcana #03`** | [`7716303154966498590`](https://www.tiktok.com/@arcana.aeternum/video/7716303154966498590) | `2026-12-06T21:17:25Z` | `29.033 s` (`720×1280`) | `Accept and you shall seek the unseen.` | `697` / `25` / `5` | `v15044gf...u78lg` | Black, `6PM GMT` | **YES** (`NCC=0.4856`) | None (`max=1.04`) | None | **Era 3 — Spec v2** (`r=0.9983`) |
| **`@initium #01`** | [`7716311872667913511`](https://www.tiktok.com/@initium.aeternum/video/7716311872667913511) | `2026-12-06T21:51:05Z` | `29.800 s` (`1080×1920`) | `Accept or Regret.` | `6,975` / `289` / `53` | `v26044gc...sntp0` | Red, `6PM GMT` | **NO** (`NCC=0.0880`) | None (`max=2.00`) | None | **Bare SFX** (`r_ini=0.8909`) |

*Timestamp & third-party source note:* Views/likes/comments above reflect the `~10:07Z` `yt-dlp --flat-playlist` listing; [`core_aeternum_audit_2026-12-07.json`](core_aeternum_audit_2026-12-07.json) records the `~10:11Z` individual video-HTML `statsV2` snapshot (`6,152`/`307`, `1,069`/`40`, `697`/`25`, `6,979`/`289`, incl. shares & saves). Intro segments are borrowed 3D explainer clips (wooden block stacking, period-costume ocean liner, hockey-goalie size comparison, swallowed button battery). Any third-party animation creators are uninvolved sources.

### 5a. Discovery & Exact Decode of `[TRANSMISSION // 7A-15]` (`VERIFIED`)

![Boosted 5x lower-band averages showing [TRANSMISSION // 7A-15] in @arcana #02 and #01 vs blank negative control #03](06_transmission_7a15_recovered.png)

On `2026-12-06`, all `110 / 110` live videos jumped from **`7A-14`** (`Nov 28–29`, 4 clips) directly to **`7A-17`** (`Nov 30–Dec 4`, 15 clips). Just `55 m 02 s` after posting its 4th Era-3 Spectrogram v2 video (`7716303154966498590`, `21:17:25Z`), `@arcana.aeternum` released **`[TRANSMISSION // 7A-15]` out of numerical order** in **`7716317328329182494`** (`2026-12-06T22:12:27Z`) and repeated it verbatim in **`7716420027846544671`** (`2026-12-07T04:50:59Z`), visible from `t ≈ 21.25 s` to `29.0 s` (`single-frame peak 60–61 / 255`; `23.2–28.5 s` mean tight-band `y = 78.5%–89.5%` `max = 52.19` & `52.22 / 255`, `mean = 3.61` & `3.60 / 255`; pairwise **`NCC = 0.994089`**, `MAE = 0.482 / 255`; wider `y = 79%–95%` `NCC = 0.994276`, `MAE = 0.354 / 255`).

```text
[TRANSMISSION // 7A-15]

VGhleSBkbyBub3Qgd2FudCB5b3UgdG8g
ZGlzY292ZXIgdGhlIEdhdGUsIGZvciBi
ZXlvbmQgaXQgbGllcyB0aGUgc3Bhcmsgb2YgYSByZXZvbHV0aW9uLg==

// END OF TRANSMISSION
```

- **Line structure note:** Unlike `7A-17` (3 independently padded Base64 lines), `7A-15` is a **single `120`-character Base64 payload** wrapped across 3 lines (`32 + 32 + 56 = 120` chars):
  - Line 1 (`32` chars): `VGhleSBkbyBub3Qgd2FudCB5b3UgdG8g` -> `They do not want you to `
  - Line 2 (`32` chars): `ZGlzY292ZXIgdGhlIEdhdGUsIGZvciBi` -> `discover the Gate, for b`
  - Line 3 (`56` chars): `ZXlvbmQgaXQgbGllcyB0aGUgc3Bhcmsgb2YgYSByZXZvbHV0aW9uLg==` -> `eyond it lies the spark of a revolution.`
- **Decoded UTF-8 plaintext (`88` bytes, exact round-trip `b64encode(b64decode(s)) == s`, `SHA-256: 63313e1ba61d97f5a57824382806358a0d51a882e1d70e8036302fff649dc777`):**
  > `They do not want you to discover the Gate, for beyond it lies the spark of a revolution.`
- **Vertical-stroke OCR disambiguation (`9` sans-serif vertical bars):** The overlaid sans-serif font renders lowercase `l` and uppercase `I` as identical straight bars at 0-based string offsets `3 ('l')`, `34 ('l')`, `42 ('I')`, `47 ('l')`, `48 ('I')`, `56 ('I')`, `66 ('l')`, `78 ('l')`, `79 ('l')`. In particular, adjacent pair `47–48` inside `dGhlIEdhdGUs` (`l` then `I`) uniquely yields ASCII `"the Gate,"` (`0x20` space); flipping offset `48` to `l` (`dGhllEdhdGUs`) produces invalid UTF-8 `b'the\x94Gate,'`.
- **Stage 11 gold-mask removal (`VERIFIED`):** Both `7A-15` videos (`#02` and `#01`) **drop the `t = 3–9 s` gold-masked portrait overlay** for the first time since Stage 0 ended on `2026-11-27T14:11:02Z` (`30` consecutive masked clips: Nov 27 `19:38Z` `#29` through Dec 6 `21:17Z` `#03`):
  - High-pass template NCC (`t = 4.5–8.5 s` avg) vs. isolated `arc#28 − ini#32` portrait: positive control `7716235378859969823` = **`0.5103` at `(50, 60)`**; `@arcana #03` (`7716303154966498590`) = **`0.4856` at `(50, 60)`**; **`@arcana #02` = `0.1150`** *(off-center)*; **`@arcana #01` = `0.0316`** *(off-center)*; negative control `@initium #01` = **`0.0880`**.
  - On `@arcana #01`'s uniform radial-blue background (`t = 5.5–10.5 s` minus `t = 1.0 s`, upper-center ROI), mean pixel delta is `+0.01` to `+0.02 / 255` (`max <= 6/255`, pure codec noise).
  - Both `#02` and `#01` share identical `29.133 s` (`874` frames at `30.0 fps`) durations and identical hard-cut envelope luminance trajectories starting at `t ≈ 19.9 s` (`18.0, 22.2, 19.3, 21.6, 14.2, 11.3, 23.8` across `20.0–23.0 s`).
- **`[TRANSMISSION // 7A-16]` status:** Still **not found (`0 / 114` videos)**.

### 5b. Full-Bandwidth `128 kb/s MP3` Spectrogram & ID3 Metadata Audit (`VERIFIED`)

![4x2 full-bandwidth 128 kb/s MP3 spectrogram audit and Era-1 clean-SFX subtraction for all 4 new videos](05_new4_spectrograms_128k.png)

- **`@arcana #03` (`7716303154966498590`, `21:17:25Z`):** **4th Era 3 Spectrogram v2 upload** (eye-in-pyramid + all 5 text rows `CURIOSITY LED YOU / BENEATH THE SURFACE. / STRANGE HOW IT / VANISHES WHEN THE / SUBJECT IS AUTHORITY.`). Correlates against `Newest` (`7716235378859969823`) `128 kb/s MP3` at `r_wf_env = 0.984106`, **`r_wf_qz = 0.998254`**, **`r_spec2d_qz = 0.956043`**, `r_spec2d_env = 0.964569` (`ΔQZ = +3.96 dB`, `p99 excess = +44.11 dB` vs. Era-1 clean reference `7715532573555903775`).
- **`@arcana #02` (`7716317328329182494`, `22:12:27Z`) & `#01` (`7716420027846544671`, `04:50:59Z`):** **Pure Era-1 bare paper-slide SFX** — zero spectrogram art or text across the entire `0–29.2 s` duration and `0–16.5 kHz` bandwidth (`r_slide_vs_era1_clean = 0.966646` and `0.937597`; `r(#01 vs #02) = 0.940601`; `ΔQZ = +0.17 dB` and `-0.15 dB`; post-`21 s` stereo difference `L − R RMS = 0.000000`). On `#01`, a faint horizontal noise-floor shelf at **`~8.6 kHz`** matches `64 kb/s HE-AACv2` SBR, consistent with `#01`'s `music.playUrl` MP3 carrying `isom` container metadata instead of raw `qt` QuickTime tags.
- **`@initium #01` (`7716311872667913511`, `21:51:05Z`):** Pure bare red-envelope SFX (`r = 0.890916` vs. prior `@initium` baseline `7716279711319477543`; `r = 0.871093` vs. `@arcana` Era-1 clean; the bright vertical strip around `t ≈ 27 s` in `Mixed − Clean` is `@initium`'s slightly broader broadband paper-slide tail, containing zero art/text).
- **ID3 `Lavf58.28.101` provenance tags (`music.playUrl` MP3s, `VERIFIED`):**
  - `@arcana #03` (`7716303154966498590`): `major_brand: qt`, `bitrate: 6912000`, `com.apple.quicktime.software = {"publicMode":"1","TEEditor":"2","isFastImport":"1","alpha_split_type":"0","transType":"1","te_is_reencode":"0","source":"5"}`, `com.apple.quicktime.copyright = 9ab1c994816371d5f2085f3985447921`.
  - `@arcana #02` (`7716317328329182494`): `major_brand: qt`, `bitrate: 6912000`, identical `TEEditor: 2` JSON with `"transType":"0"`, `com.apple.quicktime.copyright = f8cfe3202b571fd91b6165c4ec0123e3`.
  - `@arcana #01` (`7716420027846544671`): `major_brand: isom` (`compatible_brands: isomiso2avc1mp41`), `comment: vid:v15044gf0000dcb3m9nog65s8fm8kvk0`, `vid_md5: 1bcfbd2eae711e71f37d70503639a9e0`, `aigc_info: {"aigc_label_type":0}` (no `TEEditor` QuickTime tag — TikTok appears to have derived this MP3 from the transcoded `isom` video stream).
  - `@initium #01` (`7716311872667913511`): `major_brand: isom`, `bitrate: 4000000`, `maxrate: 30000000`, `TCOP: d4bcf4eec36232aa63c73e5b34d2ea51` (`Hw: 1`, `te_is_reencode: 0`), shard `v26044gc...` (matching `@initium`'s prior uploads).

---

## 6. Anonymized Public Comment Scan (`VERIFIED` negative / `COMMUNITY-REPORTED` notes)

Scanned **`187` top public comments** passively across `7` videos (`@arcana` `7716420027846544671` [`30/32`], `7716317328329182494` [`12/15`], `7716303154966498590` [`4/4`], `7716288732235681038` [`10/10`], `7716235378859969823` [`42/46`]; `@initium` `7716311872667913511` [`49/53`], `7716279711319477543` [`40/431`]). Zero commenter handles or user IDs are recorded.

- **`0` official-account / creator replies** observed across the `187` comments.
- **`0` mentions** of `@core.aeternum`, `"10 December"`, `"knockoff white"`, `7A-15`, or `7A-16`. *(Note: `@core.aeternum` itself has `0` videos and `0` comments on its active Story.)*
- Selected anonymized community remarks (`COMMUNITY-REPORTED`):
  - `@arcana` `7716317328329182494` (`2026-12-06T23:20:36Z`, `4` likes): *"Spectral message in the end"* — note our `128 kb/s MP3` audit above verifies this upload contains **no** audio spectrogram (it carries visual `[TRANSMISSION // 7A-15]` with bare SFX).
  - `@arcana` `7716235378859969823` (`2026-12-06T18:38:47Z`, `14` likes): independently noticed the lower two lines of Spectrogram v2 (*"the last two lines are 'vanishes when the subject is authority' anyone got any ideas on what the top says"* — matching the `32 kb/s` HE-AACv2 SBR cutoff explained in [`2026-12-06_spectrogram-v2-highrate`](../2026-12-06_spectrogram-v2-highrate/README.md)).

---

## 7. Reproducibility & File Integrity Manifest (`44` SHA-256 Hashes)

- **PNG metadata hygiene:** All `6` committed `.png` assets were parsed and verified to contain strictly critical chunks **`['IDAT', 'IEND', 'IHDR']`** with valid CRC-32 checksums and `0` trailing bytes.
- **Media hygiene:** All `.mp4`, `.mp3`, raw `.jpg`, raw `.png` backups, HTML pages, and raw API JSON responses stay strictly inside gitignored `ignored/swarm-core/`.

### Committed Files (`Evidence/2026-12-07_core-aeternum/`, `7` hashed assets + this `README.md`)

| File | Dimensions | Bytes | SHA-256 | Notes |
| --- | --- | ---: | --- | --- |
| [`01_arcana_following_core_aeternum.png`](01_arcana_following_core_aeternum.png) | `802×706` | `76,780` | `9094d7f061a9701de8818ac515c275b30c25c899ce160b8b06adfa64078caef8` | User screenshot #1 (`@arcana` Following modal, `Following 3`); identical to raw upload; chunks `['IDAT','IEND','IHDR']` |
| [`02_core_aeternum_profile_header.png`](02_core_aeternum_profile_header.png) | `1024×367` | `130,760` | `45b979510adeee7f54a68a579728339a8224c0f9531baff8fd7287feffe42480` | User screenshot #2 (`@core.aeternum` profile header); identical to raw upload; chunks `['IDAT','IEND','IHDR']` |
| [`03_core_aeternum_story_qr_header.png`](03_core_aeternum_story_qr_header.png) | `588×720` | `206,990` | `8bd23c9fc337bffb304b569c678daa1dcf9f84d294b1d9452b2b971b79eacde5` | Upper crop (`y=0..719`) of user screenshot #3 (active Story `Core.Aeternum · 16h ago` + QR card + full text; excludes bottom third-party artwork); chunks `['IDAT','IEND','IHDR']` |
| [`04_avatar_emblem_comparison.png`](04_avatar_emblem_comparison.png) | `2250×1470` | `1,030,305` | `ee12663a9034d37c55e7225a61cc64e1f7a052158e472b947c010970d879fdd8` | 2×3 quantitative emblem comparison vs. `t.me/aeternumsecret` and `t17_qr_card_35s.png` + residual maps; chunks `['IDAT','IEND','IHDR']` |
| [`05_new4_spectrograms_128k.png`](05_new4_spectrograms_128k.png) | `1860×1632` | `5,192,590` | `435db575fd8e8f77712a3ad4bf4d27b2645cb0d6bc248195a0fff27586f40f74` | 4×2 full-bandwidth `128 kb/s MP3` STFT (`0.5–15.8 kHz`) + Era-1 clean subtraction for all 4 new videos; chunks `['IDAT','IEND','IHDR']` |
| [`06_transmission_7a15_recovered.png`](06_transmission_7a15_recovered.png) | `1725×1230` | `506,562` | `b20d28f5789ee73e8be8702ec8a4ffa65cdf3a8ef111d5dda30f6ebefd6e77b2` | 5× lower-band average strip (`y=78.5%–89.5%`, `1:1` aspect) showing `[TRANSMISSION // 7A-15]` in `#02` & `#01` vs. blank `#03`; chunks `['IDAT','IEND','IHDR']` |
| [`core_aeternum_audit_2026-12-07.json`](core_aeternum_audit_2026-12-07.json) | *(JSON)* | `41,958` | `842a4dee34b7eb8df8ff5b98062c29345e7fff1d82ebb21f286a0eb9288d8a5f` | Sanitized structured inventory: 4 profiles, deltas, avatar metrics, stories, QR parity, reposts, 4 new videos, `7A-15`, anonymized comments & manifests |

### Local Raw Captures Kept Locally (`ignored/swarm-core/`, gitignored — `37` files)

| Local Raw File | Bytes | SHA-256 |
| --- | ---: | --- |
| `ignored/swarm-core/01_arcana_following_core_aeternum_raw.png` | `76,780` | `9094d7f061a9701de8818ac515c275b30c25c899ce160b8b06adfa64078caef8` |
| `ignored/swarm-core/02_core_aeternum_profile_header_raw.png` | `130,760` | `45b979510adeee7f54a68a579728339a8224c0f9531baff8fd7287feffe42480` |
| `ignored/swarm-core/03_core_aeternum_story_raw.jpg` | `86,247` | `f2a1012ff14b65d476c2c05df3e8352e3471f8296e17b2c0faea98840a542ccb` |
| `ignored/swarm-core/core.aeternum_profile.html` | `386,436` | `04ea0d89630f43ddec40abd4b7fa229fb76f43adcd1d5b3e8e63a54deada1a23` |
| `ignored/swarm-core/arcana.aeternum_profile.html` | `384,460` | `f7e283aeef15c788783b531af0550a14949ee3ada2ad5c9b701b395363ed24ed` |
| `ignored/swarm-core/initium.aeternum_profile.html` | `385,718` | `2d4d0e6e236cb732c0048289819e5deaf08e8b4749d0f7493483d92e089694fb` |
| `ignored/swarm-core/codex.aeternum_profile.html` | `383,040` | `b6ff81656f4ac02db85b357d5f18ef74e30ed3eb438ceed169a64958944ca61c` |
| `ignored/swarm-core/core.aeternum_avatar.jpg` | `75,390` | `27996ae04cec40dd8398cd7f54f44a924ef7fc6b26da29b8b962c06725eea242` |
| `ignored/swarm-core/arcana.aeternum_avatar.jpg` | `127,155` | `e0cb1e455d3dab064f7752a2ac1a3dbbf668d3d47ff426e0d8a506764b9b82ba` |
| `ignored/swarm-core/initium.aeternum_avatar.jpg` | `80,752` | `3e95fadfc3232445932fbfb677c3ecc8354554bc5cfe186317f6b0f0e4150a3e` |
| `ignored/swarm-core/codex.aeternum_avatar.jpg` | `117,675` | `157b64543ae2d2f8e93cdd85b5dff34df230de157b5cdd416e43238161d28b8f` |
| `ignored/swarm-core/core.aeternum_flat.jsonl` | `0` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `ignored/swarm-core/arcana.aeternum_flat.jsonl` | `29,855` | `bfb941b47764b1aeffcb6a78839d7b35b24d3d617319ac4ea57007631cd02dbd` |
| `ignored/swarm-core/initium.aeternum_flat.jsonl` | `23,542` | `c8e091e1edfd2784a6b3739e42acf0d56f65c9145b03d2a415ac2106eccc4517` |
| `ignored/swarm-core/codex.aeternum_flat.jsonl` | `14,473` | `e4122c9dfbc1b271ac98d021a4677c9e975ddbaa2822f2436210c956497ea838` |
| `ignored/swarm-core/core.aeternum_story.json` | `7,097` | `d04c073a8d3f0cff7a5748397205e64dba65a0be0d9863879803b8657c6bb3ba` |
| `ignored/swarm-core/arcana.aeternum_story.json` | `7,248` | `33c38953dc48d7a1cd93780e60fc857565c93142fb4dd235e2fb735d11a5ff18` |
| `ignored/swarm-core/initium.aeternum_story.json` | `7,057` | `6d990c884c395c7c050173e386a2875610a1d10c12775cf4cce687226170fec5` |
| `ignored/swarm-core/codex.aeternum_story.json` | `333` | `8465b446fcaa34fdbc5b6f5892e5a20a0ca226229d35e053e39ad353fe7ac19a` |
| `ignored/swarm-core/core.aeternum_story0_img0.jpg` | `383,265` | `799e124190b0a13da69de906c80ed9656db72da00d89e0fb9559734cd911701a` |
| `ignored/swarm-core/arcana.aeternum_story0_img0.jpg` | `249,439` | `db090f60961b831413ef93d8e86c2dd421c33d3a4252c1857bdee5f3591aa6f8` |
| `ignored/swarm-core/initium.aeternum_story0_img0.jpg` | `294,384` | `5f9b524a52bed3c719a4ab8d3c73a4809792d52e41a41fc4c1aac1df4386014e` |
| `ignored/swarm-core/core.aeternum_story0_music.mp3` | `1,037,387` | `2b991c5f0711246722caadf63326eedd155c15043fea76a8aa0f87f990c9afbf` |
| `ignored/swarm-core/arcana.aeternum_story0_music.mp3` | `3,044,742` | `0c4d9dcaa39332a81fb70935af55151eec73abbe3bfadc6f98ca54e3e5fe9854` |
| `ignored/swarm-core/initium.aeternum_story0_music.mp3` | `1,602,786` | `9e53591663d502823fffefa2bbead68a75a35d729e1e908320d7f67e8bb5d8de` |
| `ignored/swarm-core/core.aeternum_reposts.json` | `81,276` | `e09bae83dc0f55b412a3dfe62b880f8568f0f2cfbab62904b24d996e5b84efbd` |
| `ignored/swarm-core/arcana.aeternum_reposts.json` | `230` | `d270a2e5076c1042bc4be9618dd10fbba9e49b0531aebff8d17f9c0b4cabbbcc` |
| `ignored/swarm-core/initium.aeternum_reposts.json` | `230` | `369fadbb08637dde83fa061dd666719b3be742e0f3a5fb4c1ac365b5b8a5fca1` |
| `ignored/swarm-core/codex.aeternum_reposts.json` | `126,908` | `b3da5e1579698e7801bb3d9a65c4acf4f92bc7e5831dea6dd0038e917959a1b4` |
| `ignored/swarm-core/arc_new01_7716420027846544671.mp4` | `1,728,302` | `822034f7cf2e2deea370a23e360132c75ee7adcbb9edb302423e8dfcfdd482d1` |
| `ignored/swarm-core/arc_new01_7716420027846544671_music.mp3` | `464,651` | `d7cf2d7b70a5cd871d6ac5fb4932a4ce8c4025327d4669c80cdad45a121b7bb6` |
| `ignored/swarm-core/arc_new02_7716317328329182494.mp4` | `5,694,722` | `39cdc01525d160690ae9fe1cc4bbf5e2a5ea860e90eb4befca0cde83b8edeece` |
| `ignored/swarm-core/arc_new02_7716317328329182494_music.mp3` | `467,373` | `c13f9bf19d3265b721809dcce32072f04058d9176360664badaf687383bd7b08` |
| `ignored/swarm-core/arc_new03_7716303154966498590.mp4` | `4,667,191` | `cec812df4ceaa0c5215575c9c1208a8f9ae3f3573e40d19b0a1980d4368bd582` |
| `ignored/swarm-core/arc_new03_7716303154966498590_music.mp3` | `466,119` | `deb78015c95d78074fd764c8c8ed06affdd61746ada841fa5758fc88bc5213b5` |
| `ignored/swarm-core/ini_new01_7716311872667913511.mp4` | `2,725,646` | `18a55fc99b4027ca291012bde011e906979fe0ae57a246468be2d146a6d31393` |
| `ignored/swarm-core/ini_new01_7716311872667913511_music.mp3` | `478,018` | `34c5ef5a2a47e8be4bcdc18a74700cbbc385a70b6c3622797d236e4e63fec6d6` |

*Total recorded SHA-256 hashes:* **`44`** (`7` committed assets + `37` local raw captures). *(Additional cross-check hashes noted inline: decoded `7A-15` UTF-8 plaintext `63313e1ba61d97f5a57824382806358a0d51a882e1d70e8036302fff649dc777` and `33×33` QR module bit-matrix `3b2611bf4a0be5b55d248eed2c136e91c5d1bc978bda009bda0ae01c076c7316`.)*
