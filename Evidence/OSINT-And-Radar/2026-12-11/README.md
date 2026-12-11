# Evidence Drop — `@core.aeternum` Debut (`Transmission 001`), Telegram Posts 4–5 & Post 2 Edit, and Infrastructure Radar (2026-12-11)

- **Captured (UTC):** `2026-12-11` `11:38–11:46 UTC` (`~21.55 h` after the `2026-12-10 14:04–14:14 UTC` baseline in [OSINT-And-Radar/2026-12-10](../2026-12-10/README.md))
- **Event Context:** On `2026-12-10`, the campaign crossed a major operational milestone across both Telegram and TikTok: `t.me/aeternumsecret` published **Post 4 (`OFFICIAL DISCLAIMER`, `14:23:43Z`)** and **Post 5 (`OFFICIAL TRANSMISSION`, `21:12:50Z`)**, **edited Post 2 (`id=10`)** for the first time since Dec 4, and formally canonized **`@core.aeternum`** as *"The Society's official transmission page"* following `@core.aeternum`'s debut upload **`REPRESENTATIVE TRANSMISSION•001`** (`7717770120763936013`, `20:09:58Z`). This drop pairs with the forensic container, visual, Morse, and audio analysis of `Transmission-001.m4v` under `Evidence/Transmissions/001/`.
- **Scope:**
  1. `t.me/aeternumsecret` Dec 11 delta: public card, `/s/` redirect, avatar parity, monotonic `?embed=1` scan (`id=1..65`), newly detected **`edited &nbsp;` badge on Post 2 (`id=10`)**, and OPSEC-redacted primary-source screenshot + verbatim transcripts of **Post 4 (`id=12`)** and **Post 5 (`id=13`)**.
  2. 4-account TikTok network delta (`@core.aeternum`, `@arcana.aeternum`, `@initium.aeternum`, `@codex.aeternum`) plus confirmation that typo spelling `@core.aeternlum` does not exist (`statusCode: 10221`): live `statsV2`, bios, follow-graph shift (`@initium` followed `@core` back), coordinated multi-gate Repost + 32s video Story amplification, active QR Story parity, full `152`-video catalog diff (catching `@initium`'s first verified deletion `7716882756826893607` + `12` new uploads), and anonymized scan of `218` public comments across all `12` Dec 10–11 uploads.
  3. Baseline `python -B tools\infra_radar.py` (`228` DNS / `80` RDAP) + `python -B tools\solana_token_check.py` (`EQZn...moon` lifetime tx check) + targeted Transmission 001 / Post 5 infrastructure, CT, passive handle, and token radar (`156` new + `96` re-check DNS = `480` cumulative domains; `73` targeted RDAP = `153` total; `10/10` CertSpotter CT `HTTP 200`; `16` Telegram + `10` TikTok passive probes; DexScreener + Jupiter Lite API).
  4. Community OSINT delta (`2026-12-10 14:14Z -> 2026-12-11 11:46Z`): public allowlisted Google Doc tracker re-export (`1bPOiOtBF1lrZr5570UOKRvy3fn6n8svYB46zPEFbK44`), direct Reddit access check, Arctic Shift Reddit archive delta (`r/ArcanaAeternum` & `r/ARG`), and public web-index queries.
- **Collection Policy:** Strictly passive, read-only public OSINT per [How-The-Investigation-Works.md](../../../How-The-Investigation-Works.md) — **zero** DMs, comments, follows, signups, Discord joins, payments, or CAPTCHA/login-wall/rate-limit bypasses. Direct Reddit remained blocked (`HTTP 403` `new.json`, `HTTP 404` `.rss`), and Arctic Shift `HTTP 422` timeouts on broad `r/ARG` comment scans were respected cleanly without aggressive retries.
- **Privacy / Redaction Check:** All `7` committed sibling files (`1` stripped PNG + `6` UTF-8 LF TXT/JSON files) and this `README.md` are pure UTF-8 without BOM and strict LF (`0` `\r` bytes, `0` raw video/audio binaries). In [01_telegram_posts_4_and_5_2026-12-10.png](01_telegram_posts_4_and_5_2026-12-10.png), the top local Telegram date divider pill and both local capture-client wall-clock timestamps are masked with solid black bars, and the PNG is stripped strictly to `[IHDR, IDAT..., IEND]` (`0` ancillary chunks, `0` trailing bytes). Zero local host paths, usernames, non-UTC timestamps, signed CDN URLs, cookies, `secUid` strings, phone numbers, email addresses, retail Solana wallet addresses, TikTok commenter handles, personal Telegram/TikTok bios, raw Discord invite codes (`discord.gg/[REDACTED]`), private `t.me/+` hashes, or third-party `drive.google.com` links. Reddit handles remain anonymized via the verified 1-to-1 bijection (`contrib_1`–`contrib_7`).
- **Uninvolved Entities Note:** Pre-existing domain owners, unrelated pre-campaign TikTok/Telegram operators, and third-party source creators are documented neutrally and treated as uninvolved unless verified evidence shows otherwise.
- **Upcoming Milestones (relative to `2026-12-11`):**
  - Announced `"primary Representative"` appearance window (`t.me/aeternumsecret` Posts 3 & 5) — **future-dated** (`2026-12-15` to `2026-12-20`).
  - Main TikTok invitation & Initiation target (`1 January` / `January 1st, 6PM GMT`) — **future-dated** (`2027-01-01T18:00:00Z`).

---

## Executive Summary

| Check | Outcome (`2026-12-11 11:38–11:46 UTC`) | Status Tag |
| --- | --- | --- |
| **1. `t.me/aeternumsecret` Posts 4–5 & Post 2 Edit** | **TWO NEW OFFICIAL POSTS (`id=12, 13`) + FIRST VERIFIED EDIT OF POST 2 (`id=10`):** **Post 4 (`id=12`, `OFFICIAL DISCLAIMER`, `2026-12-10T14:23:43Z`)** explicitly disavows all cryptocurrency, token, NFT, and financial projects (`2,568` screenshot / `2.57K` embed views, ⭐ `4`); **Post 5 (`id=13`, `OFFICIAL TRANSMISSION`, `2026-12-10T21:12:50Z`, `+1 h 02 m 52 s` after `Transmission 001`)** formally names **`core.aeternum`** *"The Society's official transmission page"* while reiterating *"The Society's primary Representative will appear between 15 and 20 December"* and *"no Initiation before 1 January"* (`1,957` screenshot / `1.96K` embed views, ⭐ `3`). **Post 2 (`id=10`, originally *"No fourth official page exists."*) now displays `edited &nbsp;` in `?embed=1`** (`15,244 -> 15,257` B, absent on Dec 10 `14:05:37Z`; revised in-app body hidden behind content protection). Zero Post 6+ (`id=14..65` all absent, `0` HTTP errors). Subscribers grew **`5,540 -> 5,848`** (`+308` / `+5.56%` in `21.55 h`); paid ⭐ Stars rose **`115 -> 123`** (`+8`). Avatar (`14,051` B) and description unchanged. | `VERIFIED` |
| **2. `@core.aeternum` Debut & 4-Gate Network Delta** | **`@core.aeternlum` confirmed nonexistent (`statusCode: 10221`; user typo for `@core.aeternum`).** **`@core.aeternum` published its very first video (`7717770120763936013`, `2026-12-10T20:09:58Z`, `REPRESENTATIVE TRANSMISSION•001`, `32 s`, `3,021` plays, `285` likes, `21` comments)** — exact `vid:v12044gd0000dcdga8vog65l04ftpilg` match to `Transmission-001.m4v` (`music.id: 7717770136933600031`). **Major follow-graph & amplification shift:** **`@initium.aeternum` followed `@core.aeternum` back (`2/2 -> 3/3`; `@core` `friends 1 -> 2`)**, posted its **first-ever Repost (`0 -> 1`)** of `7717770120763936013`, and shared a **32 s video Story (`7717771969566919975`, `20:17:03Z`, `+7 m 05 s`)** using `@core`'s `music.id`; **`@arcana.aeternum`** likewise reposted `7717770120763936013` (`1 -> 2`) and shared a **32 s video Story (`7717773103593426206`, `20:21:26Z`, `+11 m 28 s`)** using the same `music.id`. **`@codex.aeternum` still lags at `2/2`** (`0` Story, `0` repost of `Transmission 001`). Combined 4-account followers grew **`92,203 -> 95,077`** (`+2,874`); `12` new Dec 10–11 uploads (`+1` `@core`, `+3` `@arcana`, `+5` `@initium`, `+3` `@codex`). **First verified `@initium` deletion:** `7716882756826893607` now returns **`statusCode: 10204 (item doesn't exist)`**. Both `@initium` and `@arcana` refreshed gold QR Stories matching the exact `33×33` QR matrix (`3b2611bf...` -> `https://t.me/aeternumsecret`). | `VERIFIED` |
| **3. Targeted Infra, CT, Handles & `EQZn...moon`** | **Zero campaign-linked external domains, certs, handles, or tokens** across **`480` domains** (`228` baseline + `156` new `Transmission 001`/Post 5 + `96` `core`/`azrael`/`council` re-check; all `11` live domains are pre-campaign false positives; unrelated `codexaeternum.com` renewed its Let's Encrypt cert Dec 10 `19:16:26Z`), **`153` authoritative RDAP checks** (`142/153` `HTTP 404`), **`10/10` CertSpotter CT `HTTP 200`** (`0` `429`s; `0` issuances across `9` candidates; `6` unchanged on control `coreaeternum.org`), **`16` Telegram + `10` TikTok passive probes** (`0` campaign hits; `@transmission001` is an unrelated `2023-11-23` 2-member group; `@codenameazrael` is an unrelated `2020-06-25` TikTok account), and DexScreener/Jupiter. **On-chain `ARCANA` (`EQZn...moon`):** **`0` new transactions** since tx #8 (`2026-12-10T08:51:28Z`; `8` lifetime txs, `4` holders, `13.308571 USDC` vault unchanged). After `>24 h` of zero trades, both DexScreener (`[]`) and Jupiter (`usdPrice=null`, `liquidity=null`) cleared Dec 10's stale cached readouts. Explicitly disavowed by Telegram Post 4. | `VERIFIED` |
| **4. Community OSINT (GDoc, Reddit & Comments)** | **Public Google Doc unchanged verbatim** since Dec 4 (`5,758` B TXT, exact SHA-256 `22c55bf8...a3ecda8d5`). **`r/ArcanaAeternum` unchanged** (`9` posts, `31` comments, `contrib_1`–`contrib_7`, `0` new items since Dec 10 `14:14Z`). **`r/ARG`:** `6` new posts (`0` campaign hits; `1yhraef`/`1yhquwr` disambiguated as unrelated Zagreb Instagram cash-prize riddle; `1yd1od6` unchanged at `4` comments; `r/ARG` comments timed out at `HTTP 422`). **Anonymized TikTok comment scan (`218` comments across all `12` Dec 10–11 uploads; `0` official replies):** commenters on `7717770120763936013` independently posted both red-dot Morse decodes (`"The light bringer shall bring the spark"` at `21:19:46Z`, `+1 h 09 m 48 s`, and `"CODENAME AZREAL. THE LIGHT BRINGER SHALL BRING THR SPARK"` at Dec 11 `04:32:53Z`), noted `"how am i subscribed"`, and asked `"What happened to no transmission on the 10th?"`. | `VERIFIED` *(captures/archive)* / `CORROBORATED` *(public Morse decodes)* |

---

## Committed Files & SHA-256 Checksums

All files below live in `Evidence/OSINT-And-Radar/2026-12-11/` (excluding `README.md` itself; `7` committed sibling files: `1` stripped PNG + `6` pure UTF-8 LF TXT/JSON files):

| File | Bytes | SHA-256 | Contents |
| --- | ---: | --- | --- |
| [01_telegram_posts_4_and_5_2026-12-10.png](01_telegram_posts_4_and_5_2026-12-10.png) | `612,349` | `499a796f8de01fd1a3e2f849ae9b769a85c8cc746235759ab17f32401295cb57` | OPSEC-redacted primary-source Telegram screenshot of Post 4 (`OFFICIAL DISCLAIMER`, `id=12`) and Post 5 (`OFFICIAL TRANSMISSION`, `id=13`); top local date pill and local capture-client clocks masked with solid black bars; PNG stripped strictly to `[IHDR, IDATx75, IEND]` |
| [google_doc_and_reddit_delta_2026-12-11.json](google_doc_and_reddit_delta_2026-12-11.json) | `6,141` | `5578bbd5f42d246a5de0d3dcdf6e734041f160efb5f98711655bf673377ac866` | Public allowlisted Google Doc TXT/HTML re-export (exact Dec 4/6/7/10 SHA-256 match), direct Reddit `403`/`404` check, anonymized `r/ArcanaAeternum` delta (`9` posts, `31` comments, `contrib_1`–`contrib_7`), `r/ARG` delta (`6` posts, `0` campaign hits), and web-index checks |
| [infra_radar_2026-12-11.txt](infra_radar_2026-12-11.txt) | `3,353` | `770765658884ec67d72784cd6aeff30fcb4298962be1e1974402f5548b40773d` | LF-normalized verbatim output of `python -B tools\infra_radar.py` (`2026-12-11 11:39:01Z`) |
| [solana_token_check_2026-12-11.txt](solana_token_check_2026-12-11.txt) | `1,965` | `a5ead52903077ad53a86c8a34e8925bcc714959897943ab9fc9b8e238aefd1bd` | LF-normalized verbatim output of `python -B tools\solana_token_check.py` (`2026-12-11 11:45:29Z`, `0` errors) |
| [targeted_infra_and_handles_2026-12-11.json](targeted_infra_and_handles_2026-12-11.json) | `18,028` | `af47452da80ab9d544252c62dcd1e301de786f35b03db7a22e76ee344254d2e0` | Targeted Transmission 001 & Post 5 DNS (`156` new + `96` re-check), RDAP (`73`), CertSpotter CT (`10/10` `HTTP 200`), passive Telegram (`16`) & TikTok (`10`) handle probes, DexScreener/Jupiter token searches, and `EQZn...moon` Dec 11 RPC/aggregator check |
| [telegram_snapshot_2026-12-11.json](telegram_snapshot_2026-12-11.json) | `14,122` | `28d51aeca04bd5db793850a09ecb268586a826d0db75f660aab85a5dc0b647c7` | Parsed `t.me/aeternumsecret` card, `/s/` redirect, avatar parity, monotonic `?embed=1` scan (`id=1..65`), Post 2 (`id=10`) newly detected `edited` marker, verbatim transcripts & dual metrics for Posts 4–5 (`id=12,13`), and subscriber/view/Star deltas vs. Dec 10 |
| [tiktok_4gates_delta_2026-12-11.json](tiktok_4gates_delta_2026-12-11.json) | `52,786` | `3e053762bbaaead01278b1c41140c03e2c31c1ad96eb9256c6ea6650b4ced04c` | Complete 4-account TikTok Dec 11 delta (`@core.aeternum` first upload `7717770120763936013`, `@core.aeternlum` nonexistent `10221`, `@initium` follow-back + first repost + first deletion `7716882756826893607`, coordinated 32s Story amplification, active Story QR parity, all `12` new Dec 10–11 uploads, and anonymized `218`-comment scan) |

### Referenced Local Raw Captures (Gitignored local capture archive under `ignored/`)

`60` local raw captures archived outside Git (**`67` total SHA-256 digests** recorded in this manifest: `7` committed + `60` raw; helper Python scripts and intermediate pre-strip PNG excluded):

| Local File | Bytes | SHA-256 | Notes |
| --- | ---: | --- | --- |
| `arcana.aeternum_flat.jsonl` | `192,773` | `f8c346cce273e670b0798d2d2a1a0e476cb7371bb9b903ef3bf215a63dd8effa` | `yt-dlp --flat-playlist` listing for `@arcana.aeternum` (`65` videos) |
| `arcana.aeternum_profile.html` | `384,943` | `b0deee6f6ad6eb18f1fa84de9f2e6225a5974d6f0d7dddb9b103ceb6556febdc` | Raw public profile HTML (`2026-12-11T11:38:38Z`, `23,546` followers) |
| `arcana.aeternum_reposts.json` | `51,605` | `270d7f718881448aa51e4f484d799e66df7a6ab47e75850a94b819d74d5726ec` | Public Reposts API (`2` items: `@core` `7717770120763936013` + `@codex` `7717033592127507715`) |
| `arcana.aeternum_story.json` | `29,938` | `99975f291196b60c0187f0f99fe83b41d791388cefd734ef3b74bed1546bd698` | Public Story API (`2` active Stories: `7717773103593426206` 32s video + `7717935858610998559` QR card) |
| `arcana.aeternum_story1_img0.jpg` | `373,191` | `e8776c549e064c26feda3bfd345e3a8742bfcfbbc2e651f2307208ef25f9e3ab` | Downloaded active Story JPEG (`1440x2560`; `33x33` QR matrix -> `https://t.me/aeternumsecret`) |
| `arcana.aeternum_video_7717711653034380575.html` | `408,968` | `aa6429908a15ea4422453ddcb43712f2bba3085493ae6246c79ccafecd6641e7` | Direct video HTML for Dec 10 `16:23:06Z` upload (`Accept or Regret.`) |
| `arcana.aeternum_video_7717737895280381215.html` | `409,291` | `f19dd83f5946961d9fabf37271c23cf6817aaad0bc6408096b339b38e32b1623` | Direct video HTML for Dec 10 `18:04:52Z` upload (`Accept or Regret the choice is yours.`) |
| `arcana.aeternum_video_7717842983248317709.html` | `411,522` | `08956cc1ddc242d2f720dfbbf0f07c097418dc0c4480ba480be6982ff4a7900a` | Direct video HTML for Dec 11 `00:52:55Z` upload (`Accept or Regret.`) |
| `arctic_aet_baseline_ids.json` | `33,004` | `73399f3989385915bf67c3adb6b55895e2effdf3ae9d72c1f5c04143934d442e` | Arctic Shift `/api/posts/ids` for all `9` baseline `r/ArcanaAeternum` posts + `r/ARG` `1yd1od6` (`HTTP 200`) |
| `arctic_aet_cmts_since_dec10.json` | `11` | `8fe32e407a1038ee38753b70e5374b3a46d6ae9d5f16cd5b73c53abaca8f5ed0` | Arctic Shift `r/ArcanaAeternum` comments after `2026-12-10T00:00Z` (`HTTP 200`, `0` new comments) |
| `arctic_aet_posts_desc.json` | `28,541` | `f63f20b81f8c2cc859df840ceb38ddb9f29966cfadd1224d1ab2a1fef974d171` | Arctic Shift `r/ArcanaAeternum` posts `sort=desc&limit=25` (`HTTP 200`, unchanged `9` posts) |
| `arctic_rarg_cmts_since_dec10.json` | `54` | `af6731f56741b0fa8252ea340ecc272e8dc9db6a5b1dee0a39fc4f956248ab23` | Arctic Shift `HTTP 422` timeout response (`r/ARG` comments `limit=100`) |
| `arctic_rarg_cmts_since_dec10_retry.json` | `54` | `af6731f56741b0fa8252ea340ecc272e8dc9db6a5b1dee0a39fc4f956248ab23` | Arctic Shift `HTTP 422` timeout response (`r/ARG` comments `limit=25` retry; stopped cleanly) |
| `arctic_rarg_posts_since_dec10.json` | `18,865` | `1029c86a33bf4d808a5af1ff3bddd1faad247c8e9d8f7d0d50c6ee1b17a3cc4c` | Arctic Shift `r/ARG` posts after `2026-12-10T14:14Z` (`HTTP 200`, `6` posts, `0` campaign hits) |
| `codex.aeternum_flat.jsonl` | `121,744` | `c6760c44b70ef68bb21092bfef0f68ceafa9f6a3c798cdbf4fb31116cada293c` | `yt-dlp --flat-playlist` listing for `@codex.aeternum` (`42` videos) |
| `codex.aeternum_profile.html` | `383,846` | `2331e8f7048b9c161895947c9fb6131a9b26951a4dad56628f6cb3e8efcf2a1f` | Raw public profile HTML (`2026-12-11T11:39:06Z`, `6,261` followers) |
| `codex.aeternum_reposts.json` | `286,615` | `df5aaaa28f2423a25b882d4b5bfb5088be4148c40edd36d7fc2f7caba5f30bce` | Public Reposts API (`11` items unchanged; `0` `@core` reposts) |
| `codex.aeternum_story.json` | `333` | `5ef029821a2edee432cb36938094a3c9473e770e9512b91ef3423441a39b0e92` | Public Story API (`TotalCount: 0`) |
| `codex.aeternum_video_7717695125400325398.html` | `410,421` | `4dd62acc2cf45d83fd21e711eef59d09c41f3ace457faefbafa8285d59eeddd4` | Direct video HTML for Dec 10 `15:18:48Z` upload (`Accept or regret.`) |
| `codex.aeternum_video_7717716558797098262.html` | `413,780` | `b4fc4716af1041ccd118577a9ad728ca04a042a26791d0bd19064efac07a6016` | Direct video HTML for Dec 10 `16:41:59Z` upload (`Accept or regret.`) |
| `codex.aeternum_video_7717755711899421974.html` | `412,016` | `ee1f1e070d18203a42c71e31d43c871d5955e68a7f2a60c54607dd1bcf3b868a` | Direct video HTML for Dec 10 `19:13:54Z` upload (`Accept or regret.`) |
| `community_sweep_meta.json` | `2,182` | `83257a6f7ae0365291b28a63bd3f7c27e1ea38eebd0fd209ba278b169217d3f3` | Raw metadata log of Google Doc, direct Reddit `403`/`404`, and Arctic Shift queries |
| `core.aeternlum_profile.html` | `379,622` | `929d55013767e823fa42ecc83852a632f624e80ae22df953f3178b239e40418b` | Direct profile HTML confirming `@core.aeternlum` returns `statusCode: 10221` (nonexistent) |
| `core.aeternum_flat.jsonl` | `2,934` | `5f36d6f1e74922304a16f89ad63493078401e3eac67d537025e42f61da35b6e4` | `yt-dlp --flat-playlist` listing for `@core.aeternum` (`1` video: `7717770120763936013`) |
| `core.aeternum_profile.html` | `384,385` | `03f9c4bc49155e6813bc57eb654f1060602ab4a4a199315b86e3d6502d38c1ee` | Raw public profile HTML (`2026-12-11T11:38:31Z`, `32,551` followers, `friends: 2`, `videos: 1`) |
| `core.aeternum_reposts.json` | `157,924` | `7fd96dd39835fbf3a70ba6ae559c2f49a14c3f6847abd3d4cb81806ff37597bb` | Public Reposts API (`6` items unchanged: `2` per original gate) |
| `core.aeternum_story.json` | `333` | `527310b43a869951a5677a2521841652ce6dc82a95570796d9a745c30614f925` | Public Story API (`TotalCount: 0`; Dec 9 Story expired) |
| `core.aeternum_video_7717770120763936013.html` | `411,624` | `16770f2d45bf0946de46028e4ce4378cf88b9deb79d47acf451deba6c6bc5910` | Direct video HTML for `@core.aeternum`'s debut `REPRESENTATIVE TRANSMISSION•001` (`vid:v12044gd0000dcdga8vog65l04ftpilg`) |
| `dex_eqzn_raw.json` | `2` | `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945` | DexScreener `/tokens/v1/solana/EQZn...moon` payload (`[]`, aged out after >24 h inactivity) |
| `google_doc_raw.html` | `19,418` | `ccf1f62b143b2efb1085abb3ad0f30522812ba4ea6ab1205f8e4b965409ff718` | Google Doc HTML export (`0` `href`, `0` `img`, `0` comments) |
| `google_doc_raw.txt` | `5,758` | `22c55bf893480c091a424f1dcd2edb1235b0b05abbf7cff0a098c94a3ecda8d5` | Google Doc TXT export (UTF-8 BOM + CRLF; exact byte-for-byte SHA-256 match vs. Dec 4/6/7/10) |
| `infra_radar_raw.txt` | `3,401` | `05935796ccbbad430d9bb9120926ca6109c3ce0ecf95226a9cd450b0b75e754b` | Raw CRLF redirected output of `python -B tools\infra_radar.py` |
| `initium.aeternum_flat.jsonl` | `162,093` | `e715d91c9754f745c510c723a601006440288c72e13c68be9b21a67f259bb1b1` | `yt-dlp --flat-playlist` listing for `@initium.aeternum` (`55` videos) |
| `initium.aeternum_profile.html` | `384,582` | `a41a0639cc360b0b9929ef92298db30670cc4692f7219bf816c1f87a875a6eef` | Raw public profile HTML (`2026-12-11T11:38:52Z`, `32,719` followers, `following: 3`, `friends: 3`) |
| `initium.aeternum_reposts.json` | `25,790` | `e6fa08031ef8ac50c90210ddc08f58d727d1f914813934ca8c177c8953d84ddf` | Public Reposts API (`1` item — first-ever repost: `@core` `7717770120763936013`) |
| `initium.aeternum_story.json` | `30,428` | `9ebb19f6569486f09e64366789c55427c98a1c1a5ca6aa4f1ef15dac71835a6f` | Public Story API (`2` active Stories: `7717771969566919975` 32s video + `7717778253045337377` QR card) |
| `initium.aeternum_story1_img0.jpg` | `294,384` | `5f9b524a52bed3c719a4ab8d3c73a4809792d52e41a41fc4c1aac1df4386014e` | Downloaded active Story JPEG (`720x1280`; byte-for-byte identical to Dec 6 & Dec 10 `@initium` QR Story) |
| `initium.aeternum_video_7717695669976272161.html` | `412,639` | `d83e24efaa46399816216c000947a076ad17fce8e4701c8d354727b258bef450` | Direct video HTML for Dec 10 `15:21:03Z` viral upload (`114.7K` views) |
| `initium.aeternum_video_7717737922375535911.html` | `417,184` | `f294e381ea7db5cde4439ef928431bd27e3fe36749e30e5375a79587abbcc60f` | Direct video HTML for Dec 10 `18:05:00Z` upload (`Accept or Regret.`) |
| `initium.aeternum_video_7717778322016587041.html` | `412,421` | `ec2efbe6047a77018230f9e281668ff727af4b2938d5e03259c8e7441f6a6e02` | Direct video HTML for Dec 10 `20:41:46Z` upload (`24,000` views; `23.9K` flat-playlist) |
| `initium.aeternum_video_7717801293774851367.html` | `414,326` | `26c3cb7b206563dd27b5ca28cac40c9f39768961f7f398cc94c453e41b0c5e5e` | Direct video HTML for Dec 10 `22:10:53Z` upload (`Accept or Regret.`) |
| `initium.aeternum_video_7717995864500882727.html` | `405,965` | `ec9c3b05bfd9db4e8da6c2886aa67188e7592bf07fe06abfce43706193729261` | Direct video HTML for Dec 11 `10:45:56Z` upload (`Accept or Regret.`) |
| `initium_removed_7716882756826893607.html` | `384,193` | `fd34c65a5f12b937ec97e11b0d47b3afa382dd0b86af46062ed37a3b24a0d9ee` | Direct video HTML confirming `@initium`'s removed `7716882756826893607` returns `statusCode: 10204 (item doesn't exist)` |
| `jup_eqzn_raw.json` | `943` | `df2df59cca5aa7701cf4fd0a724c8bf4411530271b59f6c6d6baea8ae1420bb1` | Solana Jupiter Lite API payload for `EQZn...moon` (`holders=4`, stale price/liquidity cleared to `null`) |
| `raw_telegram_posts_4_5.jpg` | `129,535` | `a1ea34cd379ce2e9b1460585fbc3dbc211147cb6cff8d88760a829353f8c0e69` | Unredacted user-captured Telegram screenshot of Posts 4 & 5 (local date pill & clocks redacted in committed PNG) |
| `solana_eqzn_sigs.json` | `1,823` | `37a5da66f74c3456dbf3fabce9f57c04748809f1cbeb9202aaeaa283092fc704` | Solana RPC `getSignaturesForAddress` (`8` lifetime signatures unchanged; `0` new txs since Dec 10 `08:51:28Z`) |
| `solana_token_check_raw.txt` | `2,001` | `c71a944fdefc149ac79f6de318d004f1a6d2833c2abf2da23180949ad8fe8bde` | Raw CRLF redirected output of `python -B tools\solana_token_check.py` (`0` errors) |
| `story_and_diff_dec11.json` | `4,053` | `78ad5c78991dda9c279197b2c8550a82681308b5f6f4c2b79795f8f1f59a85d2` | Intermediate Story verification & exact Dec 10 -> Dec 11 TikTok catalog diff JSON |
| `targeted_infra_dec11_raw.json` | `104,692` | `5294e54500271f39ce1cd9631b98dd65f6239c9bce3260ae3facda1bde0930ec` | Raw targeted Transmission 001 / Post 5 DNS, RDAP, CertSpotter CT, Telegram, TikTok, DEX, and Jupiter capture JSON |
| `telegram_aeternumsecret_raw.html` | `11,680` | `7f8440be23d2e126034be8d6b826f1728fa017fe97548417720f4c39f1085cfa` | Public `t.me/aeternumsecret` card HTML (`2026-12-11T11:38:40Z`, `5 848 subscribers`) |
| `telegram_avatar_raw.jpg` | `14,051` | `a101b2c0612ce3a3887ea5f79e1e4abe0e9a697ead5bb1cfecb93e48cf358163` | Downloaded public `og:image` JPEG (`14,051` B; byte-for-byte identical to Dec 7 & Dec 10) |
| `telegram_sweep_raw.json` | `8,903` | `e7ffd229aa66f687036c484539cb212e8a7baaac282f234177cefb5a2d05129f` | Parsed intermediate Telegram sweep JSON (`id=1..65`) |
| `tg_embed_1.html` | `14,416` | `7bb6b39e28484c63dee808083ddf0ae93107660f1a8b460905041911e6ecf766` | `t.me/aeternumsecret/1?embed=1` (`2026-12-04T06:10:29Z`, unedited) |
| `tg_embed_10.html` | `15,257` | `f17c142660ee785bb59ecd3172a1660d2d8546f9f0120eb08f9522e89332de6d` | `t.me/aeternumsecret/10?embed=1` (Post 2, `8.41K` views, **`15,257` B — NEW `edited &nbsp;` badge detected**) |
| `tg_embed_11.html` | `15,244` | `a6e434d03f72a8296a4827b3c8f14655cf5ffc1663b752bae6704454e85d9f17` | `t.me/aeternumsecret/11?embed=1` (Post 3, `7.09K` views, unedited) |
| `tg_embed_12.html` | `15,243` | `f99924536299a20e41b0a8b9511770d03dc26edf8449785c465cd79284a81ab4` | `t.me/aeternumsecret/12?embed=1` (**NEW Post 4**, `2026-12-10T14:23:43Z`, `2.57K` views, unedited) |
| `tg_embed_13.html` | `15,243` | `a71e1aaf38aa1b827fa7b84d8d85aefcc365839636a3a8f13fcd4f002273a1c7` | `t.me/aeternumsecret/13?embed=1` (**NEW Post 5**, `2026-12-10T21:12:50Z`, `1.96K` views, unedited) |
| `tg_embed_9.html` | `15,236` | `7e07fbf513a242a16ccb7bc0e6ad025741fcb44708dddc26dbbed79d6bf84ec3` | `t.me/aeternumsecret/9?embed=1` (Post 1, `8.1K` views, unedited) |
| `tiktok_comments_dec11_scan.json` | `12,390` | `dc9d0fbbe45ccb47babde3b478184d136054ae54340244cae9d126eea606410e` | Raw passive scan of `218` public comments across all `12` Dec 10–11 uploads (uncommitted) |
| `tiktok_dec11_raw.json` | `64,602` | `fcfa83ef8001d34c4e5bf063c07ee5246fc852c7ec8e68c3df4fda4a2bc481a7` | Intermediate 5-account TikTok sweep JSON (`11:38:29Z–11:39:16Z`) |

---

## 1. Telegram `t.me/aeternumsecret` Dec 11 Delta (`VERIFIED`)

Baseline reference: [OSINT-And-Radar/2026-12-10](../2026-12-10/README.md) (`2026-12-10 14:05 UTC`) and [Accounts/Telegram-AeternumSecret](../../Accounts/Telegram-AeternumSecret/README.md). Full parsed JSON: [telegram_snapshot_2026-12-11.json](telegram_snapshot_2026-12-11.json).

![](01_telegram_posts_4_and_5_2026-12-10.png)

- **Web Preview & Channel Metadata (`2026-12-11T11:38:40Z`):**
  - `https://t.me/s/aeternumsecret` still returns **`HTTP 302` -> `https://t.me/aeternumsecret`** (content-protection / web-preview restriction remains active).
  - Display name (`Aeternum Secret`), numeric channel ID (`5756838303`, verified via Base64 `data-view` `c=-5756838303`), full description text, and downloaded `og:image` JPEG (`telegram_avatar_raw.jpg`, `14,051` B, `SHA-256: a101b2c0612ce3a3887ea5f79e1e4abe0e9a697ead5bb1cfecb93e48cf358163`) remain **100% unchanged verbatim** vs. Dec 7 & Dec 10.
- **Subscriber Trajectory:**
  - `2026-12-04` afternoon (`COMMUNITY-REPORTED`, Google Doc): `156`
  - `2026-12-06T17:01:00Z` (`VERIFIED`): `2,087`
  - `2026-12-06T20:22:06Z` (`VERIFIED`): `2,344`
  - `2026-12-07T10:08:12Z` (`VERIFIED`): `2,972`
  - `2026-12-10T14:05:30Z` (`VERIFIED`): `5,540`
  - **`2026-12-11T11:38:40Z` (`VERIFIED`, raw card `"5 848 subscribers"`): `5,848`**
    - vs. Dec 10 `14:05Z` (`21.55 h` elapsed): **`+308` (`+5.56%`, `~+14.3 subs/hr`)**
    - vs. Dec 4 afternoon: **`37.49×`**

### Monotonic Message-ID Scan (`id=1..65` via `?embed=1`, `2026-12-11T11:38:42Z–11:39:25Z`)

| Msg ID | Role | Posted (UTC) | Views (`Dec 10 14:05Z`) | Views (`Dec 11 11:38Z`) | Edited Badge in `?embed=1`? | Reactions (`Dec 11 11:38Z` vs. `Dec 10 14:05Z`) |
| --- | --- | --- | ---: | ---: | --- | --- |
| `1` | `Channel created` service event | `2026-12-04T06:10:29Z` | — | — | No | — |
| `2–8` | Absent (`Post not found`) | *(pre-Post-1 setup)* | — | — | — | `7` prior sequential gaps unchanged |
| `9` | Visible **Post 1** (Purpose) | `2026-12-04T06:43:39Z` | `7.13K` | **`8.1K`** | No | ⭐ **`55` (`+0`)**, 🔥 `214` (`+7`), 👍 `113` (`+6`), ❤️ `80` (`+1`), 🗿 `33` (`+1`) |
| `10` | Visible **Post 2** (Official Pages) | `2026-12-04T09:50:26Z` | `7.31K` | **`8.41K`** | **YES (`edited &nbsp;`, NEW!)** | ⭐ **`48` (`+1`)**, 👍 `402` (`+13`), ❤️ `94` (`+4`), 🔥 `50` (`-1`), 🗿 `30` (`+1`) |
| `11` | Visible **Post 3** (`OFFICIAL NOTICE`) | `2026-12-06T16:15:49Z` | `5.7K` | **`7.09K`** | No | ⭐ **`13` (`+0`)**, 👍 `504` (`+20`), ❤️ `93` (`+1`), 🔥 `27` (`+1`), 😐 `26` (`+0`) |
| `12` | **NEW Post 4 (`OFFICIAL DISCLAIMER`)** | **`2026-12-10T14:23:43Z`** | *(absent)* | **`2.57K`** *(`2,568` raw)* | No | ⭐ **`4` (NEW)**, 👍 `189`, ❤️ `69`, 🔥 `17`, 🎉 `8` |
| `13` | **NEW Post 5 (`OFFICIAL TRANSMISSION`)** | **`2026-12-10T21:12:50Z`** | *(absent)* | **`1.96K`** *(`1,957` raw)* | No | ⭐ **`3` (NEW)**, 👍 `187`, ❤️ `46`, 🔥 `21`, 🤯 `6` |
| `14–65` | **Absent (`Post not found`)** | — | — | — | — | **Zero Post 6+ published (`52` absent IDs, `0` HTTP errors)** |

### Verbatim Transcripts of New Official Posts (`VERIFIED` primary-source screenshot + `?embed=1` UTC)

#### Post 4 (`id=12`) — `OFFICIAL DISCLAIMER`
- **Posted (UTC, via `?embed=1`):** `2026-12-10T14:23:43Z` *(published `9 m 43 s` after the Dec 10 audit closed)*
- **Views:** `2,568` *(screenshot)* / `2.57K` *(`?embed=1` at `2026-12-11T11:38:49Z`)*
- **Reactions (identical in screenshot and `?embed=1`):** ⭐ `4` *(paid Stars)*, 👍 `189`, ❤️ `69`, 🔥 `17`, 🎉 `8`
- **Text (verbatim):**
  > **OFFICIAL DISCLAIMER**
  > This invitation, and any invitation issued through or connected to this page, is **not affiliated with any cryptocurrency, crypto coin, token, NFT, investment scheme, or financial project.**
  >
  > **Any other page or individual claiming otherwise is fraudulent and is not affiliated with the Society in any capacity.**
  >
  > Official communications will never require the purchase or promotion of any cryptocurrency as a condition of entry.

#### Post 5 (`id=13`) — `OFFICIAL TRANSMISSION`
- **Posted (UTC, via `?embed=1`):** `2026-12-10T21:12:50Z` *(published `+1 h 02 m 52 s` after `@core.aeternum` uploaded `7717770120763936013`)*
- **Views:** `1,957` *(screenshot)* / `1.96K` *(`?embed=1` at `2026-12-11T11:38:50Z`)*
- **Reactions (identical in screenshot and `?embed=1`):** ⭐ `3` *(paid Stars)*, 👍 `187`, ❤️ `46`, 🔥 `21`, 🤯 `6`
- **Text (verbatim):**
  > **OFFICIAL TRANSMISSION**
  > The Society's official transmission page **core.aeternum** has released its **first transmission.**
  >
  > The page exists solely for official transmissions issued by the Society.
  >
  > The Society's primary Representative will appear **between 15 and 20 December.**
  >
  > There will be **no Initiation before 1 January.**
  >
  > There is **no early access, no early entry, and no exceptions** before **1 January.**
  >
  > Any page or individual claiming otherwise is not affiliated with the Society and should be regarded as fraudulent.

### Forensic Observations on Telegram Delta (`VERIFIED`)

1. **First Verified Edit of Post 2 (`id=10`):** Diffing `tg_embed_10.html` (`15,257` B) against Dec 10's `14:05:37Z` capture (`15,244` B, `+13` B) proves Telegram inserted **`edited &nbsp;`** inside `<span class="tgme_widget_message_meta">` between `2026-12-10T14:05:37Z` and `2026-12-11T11:38:48Z`. This simultaneously: (a) resolves the Dec 10 methodological caveat by proving Telegram **does** display edit markers on content-protected `?embed=1` widgets, and (b) establishes that the operators modified Post 2 (which originally declared *"No fourth official page exists."*) right as Post 5 formally recognized `@core.aeternum`. Because content protection still hides the body in web embeds, a fresh in-app screenshot of Post 2 (`id=10`) is needed to archive the revised wording.
2. **Formal Canonization & Role Separation of `@core.aeternum`:** Post 5 resolves the Dec 6–10 ambiguity around `@core.aeternum` by designating it *"The Society's official transmission page"* (separate from the three Invitation Gates) while distinguishing `Transmission 001` from *"The Society's primary Representative"* who *"will appear between 15 and 20 December."*
3. **Explicit Crypto Disavowal:** Post 4 (`OFFICIAL DISCLAIMER`) independently corroborates our on-chain audit ([On-Chain-Audit.md](../../../Case-File/On-Chain-Audit.md)) classifying the Solana `ARCANA` token (`EQZn...moon`) as an unofficial third-party ticker-squat.
4. **Stylometric Notes:** Post 5 preserves the DMY date format (`15 and 20 December`, `1 January`) used in Post 3 and `@arcana.aeternum`'s bio, while using straight ASCII apostrophes (`Society's`) rather than the curly apostrophes (`Society’s`) seen in Posts 2 and 3.
5. **Paid Telegram ⭐ Stars (`115 -> 123`, `+8`):** Post 1 `55` (`+0`), Post 2 `48` (`+1`), Post 3 `13` (`+0`), Post 4 `4` (NEW), Post 5 `3` (NEW).

---

## 2. Four-Account TikTok Network Dec 11 Delta & `Transmission 001` Provenance (`VERIFIED`)

Baseline reference: [OSINT-And-Radar/2026-12-10](../2026-12-10/README.md) (`2026-12-10T14:06:14Z–14:06:42Z`) and [Accounts/Core-Aeternum](../../Accounts/Core-Aeternum/README.md). Full sanitized inventory: [tiktok_4gates_delta_2026-12-11.json](tiktok_4gates_delta_2026-12-11.json).

- **Handle Spelling Resolution (`@core.aeternlum` vs. `@core.aeternum`):** Direct passive profile fetch of `https://www.tiktok.com/@core.aeternlum` (`core.aeternlum_profile.html`) returned **`statusCode: 10221`** (nonexistent), confirming the user's typo for **`@core.aeternum`** and matching both the crisp `@core.aeternum` watermark in `Transmission-001.m4v` and Telegram Post 5.

### Live Profile Metrics & Deltas (`2026-12-11T11:38:31Z–11:39:06Z` vs. `2026-12-10T14:06Z`)

| Field | `@arcana.aeternum` (Black) | `@initium.aeternum` (Red) | `@codex.aeternum` (Gold) | `@core.aeternum` (Transmission Page) |
| --- | --- | --- | --- | --- |
| **UID (`snowflake_utc`)** | `7711064258562081805` (`2026-11-22T18:27:34Z`) | `7666949009932157985` (`2026-07-26T21:17:52Z`) | `7713293957245273090` (`2026-11-28T18:39:56Z`) | `7704291364914086926` (`2026-11-04T12:25:17Z`) |
| **Followers (`statsV2`)** | **`23,546`** (`+473` / `+2.05%`) | **`32,719`** (**`+1,960` / `+6.37%`**) | **`6,261`** (`+236` / `+3.92%`) | **`32,551`** (**`+205` / `+0.63%`**) |
| **Following / `friendCount`** | `3` / `3` *(unchanged)* | **`3` / `3`** (**`+1` / `+1` — FOLLOWED `@core` BACK!**) | `2` / `2` *(unchanged)* | **`3` / `2`** (**`+0` / `+1`**) |
| **Hearts (`statsV2`)** | **`121,280`** (`+2,430`) | **`206,682`** (`+11,314`) | **`22,387`** (`+783`) | **`63,188`** (`+285` — exact likes on `7717770120763936013`) |
| **Likes / Follower Ratio** | `5.1508` | `6.3169` | `3.5756` | `1.9412` |
| **Videos (`statsV2` / `flat`)** | **`65` / `65`** (`+3` new, `0` del.) | **`56` / `55`** (`+5` new, **`-1` deleted**) | **`42` / `42`** (`+3` new, `0` del.) | **`1` / `1`** (**`+1` DEBUT!**) |
| **`bioLink` / Bio Changed?** | `null` / No | `null` / No *(empty `""`)* | `null` / No *(empty `""`)* | `null` / No *(`"The page is officially owned by the Aeternum now."`)* |
| **Active Stories (`UserStoryStatus`)** | **`1`** (`2` items: 32 s video + QR card) | **`1`** (`2` items: 32 s video + QR card) | `0` *(none)* | `0` *(Dec 9 Story expired)* |
| **Public Reposts (`hasMore: false`)** | **`2`** (**`+1`: `7717770120763936013`**) | **`1`** (**`+1` FIRST-EVER: `7717770120763936013`**) | `11` *(`+0`, `0` `@core`)* | `6` *(`+0`)* |

### Coordinated Dec 10–11 Launch Choreography (`VERIFIED`)

1. **`2026-12-10T14:23:43Z` — Telegram Post 4 (`id=12`, `OFFICIAL DISCLAIMER`):** Published `9 m 43 s` after the Dec 10 audit ended, disavowing all crypto tokens/projects.
2. **`2026-12-10T20:09:58Z` — `@core.aeternum` Debut Upload (`7717770120763936013`):** Live URL `https://www.tiktok.com/@core.aeternum/video/7717770120763936013`, caption **`REPRESENTATIVE TRANSMISSION•001`** (`U+2022` bullet), `32 s`, `1280×720` (`720p` stream), `3,021` plays / `285` likes / `21` comments / `51` collects / `29` shares (at `11:38:37Z`). Every stream `UrlKey` matches `Transmission-001.m4v`'s container identifier **`vid:v12044gd0000dcdga8vog65l04ftpilg`** (`bytevc1_1080p_1807349`, `bytevc1_720p_602218`, `bytevc1_540p_411655`, `h264_720p_895003`), with `music.id: "7717770136933600031"` (`"original sound"` — `"Core.Aeternum"`, `tos-useast5-v-27dcd7-tx`).
3. **`2026-12-10T20:17:03Z` (`+7 m 05 s`) — `@initium.aeternum` Amplification + Follow-Back:** Posted a **32-second video Story (`7717771969566919975`, `576×1024`, `2,241` plays, `34` likes)** sharing `Transmission 001`'s exact **`music.id: 7717770136933600031`**, made its **first-ever public Repost (`0 -> 1`)** of `7717770120763936013`, and **followed `@core.aeternum` back (`2/2 -> 3/3`; `@core` `friends 1 -> 2`)**.
4. **`2026-12-10T20:21:26Z` (`+11 m 28 s`) — `@arcana.aeternum` Amplification:** Posted a **32-second video Story (`7717773103593426206`, `720×1280`, `729` plays, `13` likes)** also using **`music.id: 7717770136933600031`** and reposted `7717770120763936013` (`reposts 1 -> 2`).
5. **`2026-12-10T20:41:29Z` (`+31 m 31 s`) — `@initium` QR Story Refresh:** Refreshed its `720×1280` gold QR Story (`7717778253045337377`, `294,384` B, **byte-for-byte identical** to Dec 6 & Dec 10, `SHA-256: 5f9b524a...4386014e`, exact `33×33` QR matrix `3b2611bf...` -> `https://t.me/aeternumsecret`).
6. **`2026-12-10T21:12:50Z` (`+1 h 02 m 52 s`) — Telegram Post 5 (`id=13`, `OFFICIAL TRANSMISSION`):** Formally named `core.aeternum` *"The Society's official transmission page"*; Post 2 (`id=10`) also received its first verified `edited &nbsp;` marker in this window.
7. **`2026-12-11T06:53:37Z` — `@arcana` QR Story Refresh:** Posted `1440×2560` gold QR Story (`7717935858610998559`, `373,191` B, `music: "The Ancient Chime"` by `"Hollow River"`, exact same `33×33` QR matrix `3b2611bf...` -> `https://t.me/aeternumsecret`).
8. **`@codex.aeternum` Lag:** `@codex.aeternum` remains at `following: 2 / friends: 2` (still has NOT followed `@core.aeternum` back), `0` active Stories, and `11` unchanged reposts (did NOT repost `7717770120763936013`).
9. **First Verified Video Deletion on `@initium.aeternum`:** Diffing all `152` Dec 10 baseline videos against Dec 11 `flat.jsonl` captures (`163` total) confirms exactly **1 deletion**: `@initium.aeternum` **`7716882756826893607`** (uploaded `2026-12-08T10:46:34Z`, `"Accept or Regret."`, `26 s`, `3,444` views on Dec 10). Direct `GET` returned **`statusCode: 10204, statusMsg: "item doesn't exist"`** (`initium_removed_7716882756826893607.html`).

### All `12` New Dec 10–11 Uploads Since `2026-12-10T14:14Z`

| # | Account | TikTok ID | Upload (UTC) | Dur. | Views / Likes / Cmts | Caption (Verbatim) | Notes |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| 1 | `@initium.aeternum` | `7717995864500882727` | `2026-12-11T10:45:56Z` | `23 s` | `1,499` / `134` / `16` | `Accept or Regret.` | Latest `@initium` upload |
| 2 | `@arcana.aeternum` | `7717842983248317709` | `2026-12-11T00:52:55Z` | `29 s` | `5,137` / `308` / `39` | `Accept or Regret.` | Latest `@arcana` upload |
| 3 | `@initium.aeternum` | `7717801293774851367` | `2026-12-10T22:10:53Z` | `23 s` | `1,939` / `63` / `10` | `Accept or Regret.` | Standard envelope upload |
| 4 | `@initium.aeternum` | `7717778322016587041` | `2026-12-10T20:41:46Z` | `23 s` | `24,000` / `1,042` / `153` | `Accept or Regret.` | Posted `31m 48s` after `Transmission 001` (`24.0K` video HTML / `23.9K` flat-playlist) |
| 5 | `@core.aeternum` | `7717770120763936013` | `2026-12-10T20:09:58Z` | `32 s` | `3,021` / `285` / `21` | `REPRESENTATIVE TRANSMISSION•001` | **DEBUT (`Transmission-001.m4v`, `vid:v12044gd0000dcdga8vog65l04ftpilg`)** — reposted & Story-shared by `@arcana` + `@initium` |
| 6 | `@codex.aeternum` | `7717755711899421974` | `2026-12-10T19:13:54Z` | `24 s` | `796` / `32` / `6` | `Accept or regret.` | Standard envelope upload |
| 7 | `@initium.aeternum` | `7717737922375535911` | `2026-12-10T18:05:00Z` | `23 s` | `1,539` / `71` / `7` | `Accept or Regret.` | Standard envelope upload |
| 8 | `@arcana.aeternum` | `7717737895280381215` | `2026-12-10T18:04:52Z` | `29 s` | `1,838` / `81` / `25` | `Accept or Regret the choice is yours.` | Standard envelope upload |
| 9 | `@codex.aeternum` | `7717716558797098262` | `2026-12-10T16:41:59Z` | `25 s` | `2,203` / `78` / `8` | `Accept or regret.` | Standard envelope upload |
| 10 | `@arcana.aeternum` | `7717711653034380575` | `2026-12-10T16:23:06Z` | `29 s` | `673` / `33` / `13` | `Accept or Regret.` | Standard envelope upload |
| 11 | `@initium.aeternum` | `7717695669976272161` | `2026-12-10T15:21:03Z` | `23 s` | `114,700` / `5,040` / `324` | `Accept or Regret.` | Viral (`114.7K` views) |
| 12 | `@codex.aeternum` | `7717695125400325398` | `2026-12-10T15:18:48Z` | `24 s` | `1,109` / `49` / `8` | `Accept or regret.` | Standard envelope upload |

### Anonymized Public Comment Scan (`218` Comments Across All `12` Dec 10–11 Uploads)

- **Zero official-account / creator replies** across all `218` scanned comments (`0` commenter handles/IDs stored).
- **`@core.aeternum/video/7717770120763936013` (`16` top-level comments fetched of `21` total incl. replies):**
  - Independent public Morse decodes appeared at **`2026-12-10T21:19:46Z`** (`+1 h 09 m 48 s`, `2` likes: `"The light bringer shall bring the spark"`), **`2026-12-10T22:27:43Z`** (`1` like, `1` reply: `'so body turn those glowing red dots into morse code I think they mean something when they say "those who see them find us"'`), and **`2026-12-11T04:32:53Z`** (`1` like: `"CODENAME AZREAL. THE LIGHT BRINGER SHALL BRING THR SPARK"`), independently corroborating both blinking red-dot Morse channels decoded in `Evidence/Transmissions/001/`.
  - Viewer reaction corroborated `@core.aeternum`'s repurposed follower base (`2026-12-10T20:48:43Z`: `"how am i subscribed"`) and confusion against Post 3's Dec 10 notice (`2026-12-10T20:17:47Z`: `"What happened to no transmission on the 10th?"`).
  - One comment (`2026-12-10T20:18:11Z`, `6` likes, `3` replies) promoted an unofficial fan Discord (`discord.gg/[REDACTED]`; invite code redacted, server not joined).
- Across the `11` other Dec 10–11 gate uploads, one commenter on `@codex.aeternum` `7717755711899421974` (`2026-12-10T19:33:19Z`) speculated about an audio spectrogram (`"It’s an audio file transmission i believe. We need to put it in a pictograph"`).

---

## 3. Infrastructure Radar, CT, Passive Handle Sweeps & `EQZn...moon` (`VERIFIED`)

Full structured data: [targeted_infra_and_handles_2026-12-11.json](targeted_infra_and_handles_2026-12-11.json). Verbatim LF tool logs: [infra_radar_2026-12-11.txt](infra_radar_2026-12-11.txt) and [solana_token_check_2026-12-11.txt](solana_token_check_2026-12-11.txt).

### A. Domain DNS, RDAP & TLS Sweeps (`480` Domains, `153` RDAP — `0` Campaign Matches)

| Sweep Scope | Domains (DNS) | Live DNS | RDAP Checked | Unreg. (`404`) | Assessment |
| --- | ---: | ---: | ---: | ---: | --- |
| **Baseline `infra_radar.py`** (`19` bases × `12` TLDs) | `228` | `4` | `80` | `76` | Unchanged vs. Dec 10 (`aeternum-society.com`, `aeternumsociety.com`, `codexaeternum.com`, `codexaeternum.io` — all pre-campaign). Only TLS delta: unrelated `codexaeternum.com` (`2025-02-13`, Hostinger) renewed its expired Let's Encrypt cert on **`2026-12-10T19:16:26Z`** (valid through `2027-03-10`, SANs include `anamensis.uba.codexaeternum.com`). |
| **NEW `Transmission 001` / Post 5** (`13` bases × `12` TLDs)\* | `156` | `3` | `65` | `62` | All `3` live domains are pre-campaign false positives: `thelightbringer.com` (`2012-06-25`), `thelightbringer.org` (`2026-02-23`), `bringthespark.com` (`2013-04-24`). `0` campaign domains. |
| **Re-check `core` / `azrael` / `council`** (`8` bases × `12` TLDs) | `96` | `4` | `8` | `4` | Unchanged (`coreaeternum.com`/`.org` `2013-08-28`, `aeternumcore.com` `2025-08-04`, `aeternumcore.io` `2026-09-06` — all pre-campaign). |
| **Total Dec 11 Coverage** | **`480`** | **`11`** *(all pre-campaign)* | **`153`** | **`142`** | **Zero campaign-linked domains.** |

*\*New `Transmission 001` / Post 5 bases: `codenameazrael`, `codename-azrael`, `azraelcodename`, `lightbringeraeternum`, `aeternumlightbringer`, `thelightbringer`, `bringthespark`, `sparkaeternum`, `transmission001`, `transmission-001`, `representative001`, `aeternumtransmission`, `aeternumrepresentative` across `.com`, `.xyz`, `.org`, `.net`, `.io`, `.gg`, `.co`, `.site`, `.app`, `.club`, `.shop`, `.vip` (RDAP on `.com`/`.net`/`.org`/`.io`/`.xyz`). Per user confirmation that `@core.aeternlum` was a typo for `@core.aeternum`, typosquat domains were intentionally omitted.*

### B. Exact-Domain CertSpotter CT (`10 / 10` `HTTP 200`, `0` `429`s)

- **`0` issuances (`HTTP 200`)** across all `9` candidate domains: `codenameazrael.com`, `codenameazrael.xyz`, `lightbringeraeternum.com`, `transmission001.com`, `aeternumtransmission.com`, `aeternumrepresentative.com`, `coreaeternum.com`, `coreaeternum.xyz`, `aeternumsecret.com`.
- **`6` issuances (`HTTP 200`)** on positive control **`coreaeternum.org`** (latest `not_before` `2026-10-31T00:35:49Z`, unchanged).

### C. Passive Telegram (`16`) & TikTok (`10`) Handle Probes (`0` Campaign Matches)

- **Telegram (`16` handles probed):** `13/16` unregistered (`codenameazrael`, `codename_azrael`, `lightbringeraeternum`, `aeternumlightbringer`, `bringthespark`, `transmission_001`, `representative001`, `aeternumtransmission`, `aeternumrepresentative`, `aeternum_001`, `coreaeternum`, `core_aeternum`, `aeternumcore`); **`3` existing unrelated**: `@azrael001` and `@thelightbringer` (personal accounts; display names, bios, and avatars omitted per OPSEC policy) and `@transmission001` (`2 members`, created `2023-11-23T18:13:44Z`, >3 years pre-campaign).
- **TikTok (`10` handles probed):** `9/10` not found (`statusCode: 10221`: `@codename.azrael`, `@codename_azrael`, `@lightbringer.aeternum`, `@thelightbringer.aeternum`, `@spark.aeternum`, `@representative.aeternum`, `@transmission.001`, `@transmission001`, `@aeternum.transmission`); **`1` existing pre-campaign unrelated**: `@codenameazrael` (created `2020-06-25T18:33:18Z`, `2` followers, `2` videos — >6 years pre-campaign; display name, bio, and UID omitted).

### D. Multi-Chain Tokens & Unofficial Solana `ARCANA` (`EQZn...moon`) Status

- **New Token Sweeps:** Zero campaign-linked tokens across DexScreener (`7` targeted queries: `core.aeternum`, `codename azrael`, `codenameazrael` returned `0` pairs; broad word queries returned only generic unrelated tokens) and Solana Jupiter Lite API (`6/6` targeted queries + `3/3` companion queries returned `0` matches, `HTTP 200`).
- **Unofficial `ARCANA` (`EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon`) — `0` New Transactions Since Dec 10:**
  - Authoritative Solana RPC (`slot 480190379`, `2026-12-11T11:45:29Z`) confirms **`8` lifetime transactions unchanged** — latest remains tx #8 (`2026-12-10T08:51:28Z`, slot `479738860`, signature `HZqmorLW...bMxib9J`), leaving `4` holders and the on-chain Meteora DBC curve vault unchanged at **`13.308571 USDC`** (retail signer wallets omitted).
  - **Aggregator cache expiry:** After `>24 h` of zero trading activity since tx #8, DexScreener `/tokens/v1/solana/EQZn...moon` returned an empty `[]` array (`pairs_count=0`) and Jupiter Lite API cleared its stale cached market metrics (`usd_price=None`, `mcap=None`, `liquidity=None`, `updated_at=0001-01-01T00:00:00Z`), resolving Dec 10's stale `$27.04` liquidity readout. Now explicitly disavowed by Telegram Post 4 (`OFFICIAL DISCLAIMER`).

---

## 4. Community OSINT Delta (`2026-12-10 14:14Z -> 2026-12-11 11:46Z`)

Full anonymized audit: [google_doc_and_reddit_delta_2026-12-11.json](google_doc_and_reddit_delta_2026-12-11.json).

- **Public Allowlisted Community Tracker Google Doc (`VERIFIED` unchanged):**
  - **TXT export (`2026-12-11T11:39:27Z`, `HTTP 200`):** **`5,758` bytes**, UTF-8 BOM + CRLF, `5,677` LF-normalized chars, `75` lines, **SHA-256 `22c55bf893480c091a424f1dcd2edb1235b0b05abbf7cff0a098c94a3ecda8d5` — exact byte-for-byte match vs. Dec 4/6/7/10 (`0`-char delta)**.
  - **HTML export (`2026-12-11T11:39:28Z`, `HTTP 200`):** `19,418` bytes (`-41` B vs. Dec 10 solely from dynamic CSS class renumbering); **`0` `href`, `0` `<img>`, `0` comment anchors**.
- **Arctic Shift Reddit Archive Delta (`r/ArcanaAeternum` & `r/ARG`):**
  - Direct Reddit endpoints remained blocked (`HTTP 403` `new.json`, `HTTP 404` `.rss`, `2026-12-11T11:39:28Z`; zero bypass).
  - **`r/ArcanaAeternum` (`100%` coverage, `0` new items):** Unchanged at **`9` posts** and **`31` comments** (`sum(num_comments) = 31` across all `9` threads verified via `/api/posts/ids`; `15` subscribers; exact `contrib_1`–`contrib_7` 1-to-1 bijection preserved with `0` unmapped authors). Zero Reddit threads yet mention `@core.aeternum` `Transmission 001` or Telegram Posts 4–5.
  - **`r/ARG`:** `6` posts archived since `2026-12-10T14:14Z` (`HTTP 200`, **`0` campaign hits**; `1yhraef`/`1yhquwr` disambiguated as an unrelated Zagreb, Croatia Instagram cash-prize riddle). Thread `1yd1od6` remains unchanged at `4` comments. Broad `r/ARG` comment queries (`limit=100` and `limit=25`) returned Arctic Shift `HTTP 422` timeouts and were stopped cleanly.
- **Public Web-Index Disambiguations (`3` queries):** Zero indexed external campaign pages for `site:reddit.com/r/ArcanaAeternum` (no unarchived posts), `"THE LIGHT BRINGER SHALL BRING THE SPARK" OR "CODENAME AZRAEL" aeternum` (filtered *Red Rising*, DC *Batman*, *New World: Aeternum*), or `"REPRESENTATIVE TRANSMISSION" "core.aeternum" OR "aeternumsecret"` (filtered unrelated cybersecurity reports on an unrelated `Aeternum` malware loader).
