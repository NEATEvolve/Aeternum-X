# Evidence Drop — December 10 Milestone Delta OSINT, 4-Gate TikTok, Telegram & Infrastructure Radar (2026-12-10)

- **Captured (UTC):** `2026-12-10` `14:04–14:14 UTC` (3 days / `~76 h` after the `2026-12-07 10:05–10:16 UTC` baseline in [OSINT-And-Radar/2026-12-07](../2026-12-07/README.md))
- **Milestone Context:** December 10, 2026 is the disavowed fake initiation date cited in `t.me/aeternumsecret` Post 3 (*"There will be no Initiation on 10 December."*) and the first scheduled re-check milestone in [Infrastructure-Radar.md](../../../Case-File/Infrastructure-Radar.md). This drop pairs with the forensic decode of `[TRANSMISSION // 7A-16]` ([Transmissions/7A-16](../../Transmissions/7A-16/README.md)) and the forensic inspection of the user-captured Dec 10 fraudulent white-envelope video ([Accounts/Dec-10-Copycat](../../Accounts/Dec-10-Copycat/README.md)).
- **Scope:**
  1. `t.me/aeternumsecret` public card + `/s/` redirect + avatar parity + monotonic `?embed=1` scan (`id=1..60`) vs. Dec 7 `10:08Z`.
  2. 4-account TikTok network delta (`@arcana.aeternum`, `@initium.aeternum`, `@codex.aeternum`, `@core.aeternum`): live `statsV2`, bios, `bioLink`, follow graph, active Stories + QR parity, Reposts, full `114`-video baseline diff (catching `@arcana`'s first verified deletion + `39` new uploads), and anonymized scan of `567` public comments across `24` Dec 7–10 videos.
  3. Baseline `python tools\infra_radar.py` (`228` DNS / `80` RDAP) + `python tools\solana_token_check.py` (audit of **`EQZn...moon` lifetime tx #8**) + targeted Dec 10 DNS/RDAP/CT/token sweep covering `coreaeternum` (`60`), `aeternumcouncil` (`24`), and brand-new `7A-16` keyword **`Azrael`** (`96` DNS / `40` RDAP / CT / TikTok / Telegram / DEX).
  4. Passive Dec 10 copycat handle & web-index sweep (`24` new TikTok + `24` new Telegram probes across Azrael, white-envelope, Dec 10, and Oct 10 variants + storefront/directory sweeps).
  5. Community OSINT delta: public Google Doc tracker re-export (`1bPOiOtBF1lrZr5570UOKRvy3fn6n8svYB46zPEFbK44`), Arctic Shift Reddit archive delta (`r/ArcanaAeternum` & `r/ARG`), and public web-index queries (including `"Bund der Perfektibilisten"`, `"Protocol: Azrael"`, and Dec 10 white-envelope copycat leads).
- **Collection Policy:** Strictly passive, read-only public OSINT per [How-The-Investigation-Works.md](../../../How-The-Investigation-Works.md) — **zero** DMs, comments, follows, signups, Discord joins, payments, or CAPTCHA/login-wall/rate-limit bypasses. Direct Reddit remained blocked (`HTTP 403` `new.json`, `HTTP 404` `.rss`), CertSpotter hit `HTTP 429` on query #11 (`protocolazrael.com`) and stopped cleanly, and Arctic Shift `HTTP 422` timeouts on broad queries were respected without aggressive retries.
- **Privacy / Redaction Check:** All `6` committed sibling data files (`2.0–47.5 KB`) and this `README.md` are pure UTF-8 without BOM and strict LF (`0` `\r` bytes, `0` raw media binaries). Zero local paths, usernames, hostnames, non-UTC timestamps, signed CDN URLs, cookies, `secUid` strings, phone numbers, email addresses, retail Solana wallet addresses, TikTok commenter handles, personal Telegram/TikTok copycat bios, private `t.me/+...` invite hashes, raw Discord invite codes, or third-party `drive.google.com` links. Reddit handles on `r/ArcanaAeternum` are anonymized with a verified 1-to-1 bijection (`contrib_1`–`contrib_7`) matching the Dec 6 and Dec 7 audits.
- **Uninvolved Creators & Pre-Existing Entities Note:** Pre-existing domain owners, unrelated pre-campaign TikTok/Telegram operators, and third-party source creators (`aras4rt`, `Zack D. Films`) are documented neutrally and treated as uninvolved unless verified evidence shows otherwise.
- **Upcoming Milestones (relative to `2026-12-10`):**
  - Announced `"official Representative of the Society"` window (`t.me/aeternumsecret` Post 3) — **future-dated** (`2026-12-15` to `2026-12-20`).
  - Main TikTok invitation countdown target (`January 1st, 6PM GMT`) — **future-dated** (`2027-01-01T18:00:00Z`).

---

## Executive Summary

| Check | Outcome (`2026-12-10 14:04–14:14 UTC`) | Status Tag |
| --- | --- | --- |
| **1. `t.me/aeternumsecret` Delta** | **Still NO Post 4+** (`id=12..60`, all `49` IDs return `Post not found`, `0` HTTP errors; existing IDs remain `1, 9, 10, 11`). Display name (`Aeternum Secret`), numeric ID (`5756838303`), description, and avatar JPEG (`14,051` B, SHA-256 `a101b2c0...358163`) are **100% unchanged**. Post 2 (`id=10`) shows **no edit badge or timestamp change** in `?embed=1` (`15,244` B; *in-app caveat retained*). Subscribers surged **`2,972` → `5,540`** (**`+2,568` / `+86.4%`** in `75.95 h`, `~+33.8 subs/hr`, **`35.51×`** vs. Dec 4 `156`). **Paid ⭐ Stars rose `113` → `115` (`+2`):** Post 1 `55` (`+0`), Post 2 `47` (`+1`), Post 3 `13` (`+1`). Post 3 views jumped **`1.95K` → `5.7K`** (`2.92×`). | `VERIFIED` |
| **2. 4-Account TikTok Network Delta** | Combined 4-account followers grew **`76,229` → `92,203`** (**`+15,974`**), led by `@initium.aeternum` (**`18,099` → `30,759`, `+12,660` / `+70.0%`**); `@core.aeternum` dipped **`32,380` → `32,346` (`-34`)** with `0` videos. **Follow graph unchanged:** `@initium` (`2/2`) and `@codex` (`2/2`) STILL have **not** followed `@core.aeternum` back (`@core` `3` following / `1` friend; `@arcana` `3/3`). **Two notable shifts:** (a) **`@core.aeternum` stripped all three `@Arcana`/`@Initium`/`@Codex` tags from its bio** (now solely `"The page is officially owned by the Aeternum now."`) while reposting `3` more gate videos (`3 → 6`) and posting a fresh Dec 9 active Story (`7717448164801891614`, identical `33×33` QR -> `t.me/aeternumsecret`); (b) **`@arcana.aeternum` deleted its first verified video** — Dec 6 #03 `7716303154966498590` (4th Era-3 Spectrogram v2) now returns **`statusCode: 10204 (status_deleted)`** — while uploading **`+14` new videos** (`49 → 62` net; `@initium` `+14` [`flat=51`, `videoCount=52`], `@codex` `+11` [`39`]). `@arcana` also added its first Repost (`0 → 1`: `@codex` `7717033592127507715`). | `VERIFIED` |
| **3. Dec 10 Copycat & `Azrael` Passive Audit** | Forensic review of the user-captured Dec 10 fraudulent white-envelope video (`18m 56.40s`, `2026-12-10T05:00:48Z`) yielded **zero** embedded `@handle`, Telegram link, QR code, domain, checkout link, or wallet (pairing an AI-TTS `"October 10th"` Bitcoin script with a spliced `"$10,000 / DM me personally on TikTok"` pitch). Passive sweeps of **`24` new TikTok handles** (`8` Azrael + `16` Dec 10/white-envelope/Oct 10; cumulative `75`) and **`24` new Telegram handles** (`10` Azrael + `14` Dec 10/white-envelope/Oct 10; cumulative `168`), plus `567` Dec 7–10 TikTok comments and `8` web queries, found **`0` campaign or Dec 10 copycat matches** (`@protocolazrael` is an unrelated `2025-04-20` account; `@aeternum.lux` is an empty `2026-09-29` account; `@theotherside10` is a 2-sub `2024-12-09` channel). | `VERIFIED` *(negative passive sweeps)* |
| **4. Infrastructure, CT & `EQZn...moon` Tx #8** | **Zero campaign-linked external domains, certs, storefronts, or new tokens** across **`408` domains** (`228` baseline + `60` core + `24` council + **`96` Azrael**), **`155` authoritative RDAP** checks (`147/155` `HTTP 404`; all `8` registered are pre-campaign false positives; unrelated `codexaeternum.com` Let's Encrypt cert expired `2026-12-08`), **`10/10` CertSpotter `HTTP 200`** (`0` issuances on `9` candidates; `6` on positive control `coreaeternum.org`; clean stop at `HTTP 429` on query #11), and DexScreener/Jupiter. **On-chain delta:** unofficial Solana `ARCANA` (`EQZn...moon`) recorded **lifetime tx #8** on **`2026-12-10T08:51:28Z`** (slot `479738860`) — a second retail holder fully exited **`2,775,411.440918 ARCANA`** (`-13.918060 USDC` gross curve outflow: `12.928061 USDC` net + `0.989999 USDC` fee), slashing the real on-chain curve USDC reserve **`-51.1%` (`27.23 → 13.31 USDC`)** and dropping holders **`5 → 4`** *(Jupiter's cached `liquidity` field remained stale at `$27.04`)*. | `VERIFIED` |
| **5. Community OSINT (GDoc & Reddit)** | **Public Google Doc unchanged verbatim** since Dec 4 (`5,758` B TXT, exact SHA-256 `22c55bf8...a3ecda8d5`, `0`-char delta; `0` `href`/`img`/comments). **`r/ArcanaAeternum` grew `8 → 9` posts & `30 → 31` comments (`100%` coverage across `contrib_1`–`contrib_7`, `15` subs):** **`post:1yg4ja4`** (`2026-12-08T18:28:40Z`, `contrib_3`) titled **`"Newest transmission 7a-16"`** (`"Translates to protocol Azreal has been invoked"`, corroborating the `2026-12-08T15:22:53Z` TikTok comment on `7716950907560283422`) and **`cmt:19trrmies17ol`** (`2026-12-07T16:13:09Z`, `contrib_1`, `"Pinned!"` stickying `1yel9hd`). **`r/ARG`:** `14` posts & `19` comments since Dec 7 `10:16Z` (`0` campaign hits; `1yd1od6` unchanged at `4` comments). Zero mentions of `@core.aeternum`, `"Bund der Perfektibilisten"`, IG riddle, DM screenshots, or Dec 10 white-envelope video. | `VERIFIED` *(archive records)* / `CORROBORATED` *(Dec 8 `7A-16` debut)* |

---

## Committed Files & SHA-256 Checksums

All files below live in `Evidence/OSINT-And-Radar/2026-12-10/` (excluding `README.md` itself; `6` committed sibling data files, pure UTF-8 LF):

| File | Bytes | SHA-256 | Contents |
| --- | ---: | --- | --- |
| [google_doc_and_reddit_delta_2026-12-10.json](google_doc_and_reddit_delta_2026-12-10.json) | `15,313` | `1d9587fae40bb784a6194c985ca1cf01b9a62e15a209bdae4af22825dddf9d0c` | Public Google Doc TXT/HTML re-export (exact Dec 6/7 SHA-256 match), anonymized `r/ArcanaAeternum` delta (`9` posts, `31` comments, `contrib_1`–`contrib_7`), `r/ARG` delta, and web-index checks |
| [infra_radar_2026-12-10.txt](infra_radar_2026-12-10.txt) | `3,557` | `a151c2efa0224fe48b3aef12aa4f596adc414f20452545423a684257a68a3116` | LF-normalized verbatim output of `python tools\infra_radar.py` (`2026-12-10 14:04:27Z`) |
| [solana_token_check_2026-12-10.txt](solana_token_check_2026-12-10.txt) | `2,017` | `a6de9ad467eeec1aeda1df8f6d7ef963bec30e0b34f20700240110fda56d8e86` | LF-normalized verbatim output of `python tools\solana_token_check.py` (`2026-12-10 14:04:37Z`) |
| [targeted_infra_and_copycat_2026-12-10.json](targeted_infra_and_copycat_2026-12-10.json) | `18,872` | `9a7e9eb88297ce31e2117952b3a7bcea3775a99a681979add4dcb2a816222141` | Targeted DNS (`60` core + `24` council + `96` Azrael), RDAP (`35` + `40`), CertSpotter CT (`10` `200` + `1` `429`), DexScreener/Jupiter extra queries, `EQZn...moon` tx #8 audit, and passive copycat/Azrael probes (`24` TikTok + `24` Telegram) |
| [telegram_snapshot_2026-12-10.json](telegram_snapshot_2026-12-10.json) | `8,104` | `f4e6a4679866cd68b3225388da66ed9831440bae254a5944b7ada9e64a24f571` | Parsed `t.me/aeternumsecret` card, `/s/` redirect, avatar parity, monotonic `?embed=1` scan (`id=1..60`), Post 2 edit check, and subscriber/view/reaction/paid-Star deltas vs. Dec 7 |
| [tiktok_4gates_delta_2026-12-10.json](tiktok_4gates_delta_2026-12-10.json) | `47,524` | `50e7f4134326109a24aabce909da20d3f1f5f291d5075c00f918d7a2f277fd2c` | Complete 4-account TikTok Dec 10 delta (`statsV2`, follow graph, `@core.aeternum` bio edit, active Stories & QR parity, Reposts, deleted `7716303154966498590`, `39` new uploads, anonymized `567`-comment scan) |

### Referenced Local Raw Captures (Gitignored local capture archive under `ignored/`)

`59` local raw captures archived outside Git (**`65` total SHA-256 digests** recorded in this manifest: `6` committed + `59` raw; helper Python scripts excluded from capture count):

| Local File | Bytes | SHA-256 | Notes |
| --- | ---: | --- | --- |
| `arcana.aeternum_flat.jsonl` | `183,903` | `a7c5042c5e3d150bddb62584bd8397fbd9da5d12656178045871318202c7bc6a` | `yt-dlp --flat-playlist` listing for `@arcana.aeternum` (`62` videos) |
| `arcana.aeternum_profile.html` | `382,970` | `3b6ee4a18196c1a63543bc3f2b26ef5100393cd83d9454849626eccbda994c0c` | Raw public profile HTML (`2026-12-10T14:06:14Z`, `23,073` followers) |
| `arcana.aeternum_reposts.json` | `26,050` | `b62aac7f4d884f4b91c557a7d4d299cd8f50d6ad322b87811683965cf41ffc4a` | Public Reposts API (`1` item: `@codex.aeternum` `7717033592127507715`) |
| `arcana.aeternum_story.json` | `333` | `05e9ae005c1275351d95fe9d10e8af10ca5a451dd8edd5648e3dbe2100c14925` | Public Story API (`TotalCount: 0`) |
| `arcana_removed_7716303154966498590.html` | `385,187` | `d20911ce5fce74a25cc79beeca0a876504948b1bb9b83e6942e135b50d4800bb` | Direct video HTML confirming `statusCode: 10204 (status_deleted)` |
| `arctic_1yd1od6_post.json` | `21,240` | `2a5570b773a84aaaa8526beacb59d4b612b06d7eecd705cc1962cf79d7b69587` | Arctic Shift `/api/posts/ids` for `1yd1od6` and baseline threads (`HTTP 200`) |
| `arctic_aet_baseline8_ids.json` | `30,562` | `70684a172558c1bfb5e610d5543d67a169b21821cb34dcebe72f7bc54cd741de` | Arctic Shift `/api/posts/ids` for all `8` Dec 7 `r/ArcanaAeternum` posts + `1yd1od6` (`HTTP 200`) |
| `arctic_aet_cmts_all_retry.json` | `54` | `af6731f56741b0fa8252ea340ecc272e8dc9db6a5b1dee0a39fc4f956248ab23` | Arctic Shift `HTTP 422` timeout response (`r/ArcanaAeternum` full-history comments retry) |
| `arctic_aet_cmts_since_dec7.json` | `2,315` | `b61b78048c9ae565bcba5281d79f8498c80bce952431401c2a1daf530941f26e` | Arctic Shift `r/ArcanaAeternum` comments after `2026-12-07T10:16Z` (`HTTP 200`, `1` new comment: `19trrmies17ol`) |
| `arctic_aet_comments.json` | `54` | `af6731f56741b0fa8252ea340ecc272e8dc9db6a5b1dee0a39fc4f956248ab23` | Arctic Shift `HTTP 422` timeout response (`r/ArcanaAeternum` unfiltered asc comments) |
| `arctic_aet_comments_desc.json` | `54` | `af6731f56741b0fa8252ea340ecc272e8dc9db6a5b1dee0a39fc4f956248ab23` | Arctic Shift `HTTP 422` timeout response (`r/ArcanaAeternum` unfiltered desc comments) |
| `arctic_aet_posts.json` | `54` | `af6731f56741b0fa8252ea340ecc272e8dc9db6a5b1dee0a39fc4f956248ab23` | Arctic Shift `HTTP 422` timeout response (`r/ArcanaAeternum` unfiltered asc posts) |
| `arctic_aet_posts_desc.json` | `28,541` | `d89426083d10f5c33068f133506b371952c2524c401dee7afe7507e5c997bed1` | Arctic Shift `r/ArcanaAeternum` posts `sort=desc&limit=15` (`HTTP 200`, all `9` posts incl. `1yg4ja4`) |
| `arctic_aet_posts_retry.json` | `54` | `af6731f56741b0fa8252ea340ecc272e8dc9db6a5b1dee0a39fc4f956248ab23` | Arctic Shift `HTTP 422` timeout response (`r/ArcanaAeternum` posts Dec 1+ retry) |
| `arctic_aet_posts_since_dec7.json` | `54` | `af6731f56741b0fa8252ea340ecc272e8dc9db6a5b1dee0a39fc4f956248ab23` | Arctic Shift `HTTP 422` timeout response (`r/ArcanaAeternum` posts `after=Dec 7`) |
| `arctic_im_aeternum_posts.json` | `54` | `af6731f56741b0fa8252ea340ecc272e8dc9db6a5b1dee0a39fc4f956248ab23` | Arctic Shift `HTTP 422` timeout response (`r/InternetMysteries` `query=aeternum`) |
| `arctic_rarg_7a16_cmts.json` | `54` | `af6731f56741b0fa8252ea340ecc272e8dc9db6a5b1dee0a39fc4f956248ab23` | Arctic Shift `HTTP 422` timeout response (`r/ARG` `body=7A-16`) |
| `arctic_rarg_aeternum_cmts.json` | `54` | `af6731f56741b0fa8252ea340ecc272e8dc9db6a5b1dee0a39fc4f956248ab23` | Arctic Shift `HTTP 422` timeout response (`r/ARG` `body=aeternum`) |
| `arctic_rarg_aeternum_posts.json` | `54` | `af6731f56741b0fa8252ea340ecc272e8dc9db6a5b1dee0a39fc4f956248ab23` | Arctic Shift `HTTP 422` timeout response (`r/ARG` `query=aeternum`) |
| `arctic_rarg_cmts_since_dec7.json` | `46,017` | `19c14e2254068837d552cfd7e7940fec285f83a384432c2619af714a2862c15d` | Arctic Shift `r/ARG` comments since Dec 7 `10:16Z` (`HTTP 200`, `19` comments, `0` campaign hits) |
| `arctic_rarg_perfektibilisten_cmts.json` | `54` | `af6731f56741b0fa8252ea340ecc272e8dc9db6a5b1dee0a39fc4f956248ab23` | Arctic Shift `HTTP 422` timeout response (`r/ARG` `body=Perfektibilisten`) |
| `arctic_rarg_posts_dec7_desc.json` | `50,177` | `89fce091f2519445da9ce3988b9cb7bd93258e87261687d47c13f5acffb0a2e0` | Arctic Shift `r/ARG` posts since Dec 7 `10:16Z` desc (`HTTP 200`, `14` posts, `0` campaign hits) |
| `arctic_rarg_posts_since_dec7.json` | `50,177` | `742f49cdb0c93a3fb687153a7e32b63b0689f572db4ca715429dc99feb8e5cce` | Arctic Shift `r/ARG` posts since Dec 7 `10:16Z` asc (`HTTP 200`, `14` posts, `0` campaign hits) |
| `azrael_sweep_raw.json` | `6,456` | `9c442cc98fafde1d4ee559b06422b6b11a53cdc764d59a686501a388bedf44e9` | Raw passive `Azrael` / `protocolazrael` DNS/RDAP/CT/TikTok/Telegram/token capture |
| `codex.aeternum_flat.jsonl` | `113,025` | `a20f6d5577e6e044509d583a6ecfda071586279868f5166f071ceb9fab26b199` | `yt-dlp --flat-playlist` listing for `@codex.aeternum` (`39` videos) |
| `codex.aeternum_profile.html` | `381,316` | `7eff1447524bd427cf3624668edc0eb1a5bbba33501a5f561d01417c17fd2228` | Raw public profile HTML (`2026-12-10T14:06:29Z`, `6,025` followers) |
| `codex.aeternum_reposts.json` | `287,071` | `ce0a921a7fdcfc1ad4592039241d9ec01a0eba7aea1bab3f96b0e0ebc7d69718` | Public Reposts API (`11` items; `7` `@arcana`, `4` `@initium`, `0` `@core`) |
| `codex.aeternum_story.json` | `333` | `2e2292a9e8cc02dabee896b3c72d71e9fc3b84cc9c2010415a6bef9ed45413dc` | Public Story API (`TotalCount: 0`) |
| `community_sweep_meta.json` | `4,124` | `71e4309397af090c227836be14ca288a74adadf2580192928d0d3e5146c72503` | Raw metadata log of Google Doc, direct Reddit `403`/`404`, and initial Arctic Shift calls |
| `copycat_dec10_probe_raw.json` | `4,385` | `1558b5dd11dc994c2ee68d088756d6546877352a2340eeffc3ab9a7e27b906eb` | Raw passive probe of `16` TikTok & `14` Telegram Dec 10/white-envelope/Oct 10 handles |
| `core.aeternum_flat.jsonl` | `0` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `yt-dlp --flat-playlist` listing for `@core.aeternum` (`0` bytes, `0` videos) |
| `core.aeternum_profile.html` | `381,784` | `677d270aa9acc78d15484661099d68285e073cbc14dd4968944675cd83f2627e` | Raw public profile HTML (`2026-12-10T14:06:35Z`, `32,346` followers, updated bio) |
| `core.aeternum_reposts.json` | `157,906` | `a39cbd0bc630eb473bab66efd52742e750b240bffbc72aa7f8e03a87fbbc9b2d` | Public Reposts API (`6` items: `2` per original gate) |
| `core.aeternum_story.json` | `6,126` | `db4900cd4e9446a11995face8aed070f446fe6ae5cee850c2ce414ff74295af5` | Public Story API (`1` active Story `7717448164801891614`, `2026-12-09T23:20:39Z`) |
| `core.aeternum_story0_img0.jpg` | `385,564` | `4c896cf933763359fcec0d371e15fd921e77a5ad21a9dd3fe3519c6e82d240ef` | Downloaded active Story JPEG (`1440x2560`; bit-identical `33x33` QR matrix -> `t.me/aeternumsecret`) |
| `dex_eqzn_raw.json` | `690` | `a70c4a9a7f696eef54d1c050e02691a0e2d461b0f0d0cc46d9ba3eca6eb76167` | DexScreener `/tokens/v1/solana/EQZn...moon` payload (`volume.h24 = $13.98`, `1` sell) |
| `google_doc_raw.html` | `19,459` | `3bfb58480d472c27b69514900d218ab297a605bd8efc5862070a83075830f68a` | Google Doc HTML export (`0` `href`, `0` `img`, `0` comments) |
| `google_doc_raw.txt` | `5,758` | `22c55bf893480c091a424f1dcd2edb1235b0b05abbf7cff0a098c94a3ecda8d5` | Google Doc TXT export (UTF-8 BOM + CRLF; exact byte-for-byte SHA-256 match vs. Dec 6 & Dec 7) |
| `infra_radar_raw.txt` | `3,608` | `5cf5b449bf72f9ffd59859c724158a034f741e21de5863b5c80b12f6cb7179ad` | Raw CRLF redirected output of `python tools\infra_radar.py` (`51` B longer than LF log) |
| `initium.aeternum_flat.jsonl` | `150,260` | `f8b14e6f46f809d01528ac714977623160392dfbe368819a3b2f81aa0f934fba` | `yt-dlp --flat-playlist` listing for `@initium.aeternum` (`51` videos) |
| `initium.aeternum_profile.html` | `383,844` | `e1dde403c243c1db9545bf3688317841f2f6188a7f904d9f0694af7b8f51fc3e` | Raw public profile HTML (`2026-12-10T14:06:22Z`, `30,759` followers) |
| `initium.aeternum_reposts.json` | `230` | `aea6781e2cb9546254348ef44820700e2794f1a23a2f39277730a0e521c63613` | Public Reposts API (`0` items) |
| `initium.aeternum_story.json` | `7,772` | `183bbc760048b08af9f1c7869c9cf02aa4cdaef594e9766efa1b0a3a9939d879` | Public Story API (`1` active Story `7717392344181509415`, `2026-12-09T19:43:55Z`) |
| `initium.aeternum_story0_img0.jpg` | `294,384` | `5f9b524a52bed3c719a4ab8d3c73a4809792d52e41a41fc4c1aac1df4386014e` | Downloaded active Story JPEG (`720x1280`; byte-for-byte identical to Dec 6 `@initium` Story) |
| `jup_eqzn_raw.json` | `1,248` | `ccea4ab012a1b51f5ac252382ec9ab02f1c478361a3bf0990191dd2b032e1799` | Solana Jupiter Lite API payload for `EQZn...moon` (`holders=4`, `priceBlockId=479738860`) |
| `solana_eqzn_sigs.json` | `1,823` | `37a5da66f74c3456dbf3fabce9f57c04748809f1cbeb9202aaeaa283092fc704` | Solana RPC `getSignaturesForAddress` (`8` lifetime signatures) |
| `solana_eqzn_tx8.json` | `14,225` | `755d4daa0146af8a1758831624d197f7db23446ecc7ba3a863475fab759d97bf` | Solana RPC `getTransaction` (`jsonParsed`) for lifetime tx #8 (`2026-12-10T08:51:28Z`, slot `479738860`) |
| `solana_token_check_raw.txt` | `2,053` | `d467542b305379149a0b14910986c5a0403f69f27fef2eeb3f47e39158c1d2b5` | Raw CRLF redirected output of `python tools\solana_token_check.py` |
| `targeted_infra_dec10_raw.json` | `4,217` | `b31f952280fc898eaf87958500d566b07f6fa52ad1a363783db8f68e36e75f14` | Raw targeted `coreaeternum` + `aeternumcouncil` DNS/RDAP/CT/token sweep JSON |
| `telegram_aeternumsecret_raw.html` | `11,679` | `8f83250fc478888664392856a20ae5f12aa06780d22d122a11cb1697ea1744e1` | Public `t.me/aeternumsecret` card HTML (`2026-12-10T14:05:30Z`, `5 540 subscribers`) |
| `telegram_avatar_raw.jpg` | `14,051` | `a101b2c0612ce3a3887ea5f79e1e4abe0e9a697ead5bb1cfecb93e48cf358163` | Downloaded public `og:image` JPEG (byte-for-byte identical to Dec 7 baseline) |
| `telegram_sweep_raw.json` | `5,727` | `0bfce763ea48d1cbbd1cd5a71156fc78436378e6cd0a3690bb6161e63c9d852c` | Parsed intermediate Telegram sweep JSON (`id=1..60`) |
| `tg_embed_1.html` | `14,416` | `a8dd6c80f07c339b29fac72a59376ee9e150ffd3a50cef4c154f7a68a18e79c4` | `t.me/aeternumsecret/1?embed=1` (`2026-12-04T06:10:29Z`) |
| `tg_embed_10.html` | `15,244` | `ad42ff67e03f04f4e45bc5ff8d98f215a039068d3542d2213fa165e84d45438b` | `t.me/aeternumsecret/10?embed=1` (Post 2, `7.31K` views, unchanged `15,244` B) |
| `tg_embed_11.html` | `15,243` | `55f02b18fb7185d790b83e258875b4e6626086f2ff2ccb9e3e868fe217963128` | `t.me/aeternumsecret/11?embed=1` (Post 3, `5.7K` views) |
| `tg_embed_9.html` | `15,237` | `bad1ac6dc8f9011ad399838ccf3964fa7998f063c84e86f843f839de5f541d55` | `t.me/aeternumsecret/9?embed=1` (Post 1, `7.13K` views) |
| `tiktok_4gates_raw.json` | `43,950` | `ccdb9655007a1b762bc84671b6dd10f475734c7f0276fd3ac398cc9c550386af` | Intermediate 4-account TikTok sweep JSON (`14:06:14Z–14:06:42Z`) |
| `tiktok_catalog_diff.json` | `1,753` | `10eb88f8c4d7077da630315f25b29158721d371a6db0c17c101e08e5e13d2fc3` | Exact `114`-video catalog diff vs. Dec 7 baseline + `7716303154966498590` deletion check |
| `tiktok_comments_dec10_scan.json` | `12,436` | `1be1553c597942124575081807e80dc92b55079a82d6f7e8a45952574764510d` | Raw passive scan of `567` public comments across `24` Dec 7–10 videos (uncommitted) |

---

## 1. Telegram `t.me/aeternumsecret` Dec 10 Delta (`VERIFIED`)

Baseline reference: [OSINT-And-Radar/2026-12-07](../2026-12-07/README.md) (`2026-12-07 10:08 UTC`), [OSINT-And-Radar/2026-12-06](../2026-12-06/README.md) (`2026-12-06 20:22 UTC`), and [Accounts/Telegram-AeternumSecret](../../Accounts/Telegram-AeternumSecret/README.md). Full parsed JSON: [telegram_snapshot_2026-12-10.json](telegram_snapshot_2026-12-10.json).

- **Web Preview & Channel Metadata (`2026-12-10T14:05:29Z–14:05:30Z`):**
  - `https://t.me/s/aeternumsecret` returned **`HTTP 302` → `https://t.me/aeternumsecret`** (content-protection / web-preview restriction remains active).
  - Display name (`Aeternum Secret`), numeric channel ID (`5756838303`, verified via Base64 `data-view` payload `c=-5756838303`), and full description text are **100% unchanged verbatim** vs. Dec 6 & Dec 7.
  - Downloaded `og:image` (`telegram_avatar_raw.jpg`, `14,051` B, `cdn5.telesco.pe`; signed URL excluded) matches Dec 7 **byte-for-byte** (`SHA-256: a101b2c0612ce3a3887ea5f79e1e4abe0e9a697ead5bb1cfecb93e48cf358163`).
- **Subscriber Trajectory:**
  - `2026-12-04` afternoon (`COMMUNITY-REPORTED`, Google Doc): `156`
  - `2026-12-06T17:01:00Z` (`VERIFIED`): `2,087`
  - `2026-12-06T20:22:06Z` (`VERIFIED`): `2,344`
  - `2026-12-07T10:08:12Z` (`VERIFIED`): `2,972`
  - **`2026-12-10T14:05:30Z` (`VERIFIED`, raw card `"5 540 subscribers"`): `5,540`**
    - vs. Dec 7 `10:08Z` (`75.95 h` elapsed): **`+2,568` (`+86.4%`, `~+33.8 subs/hr`)**
    - vs. Dec 6 `20:22Z`: **`+3,196` (`2.36×`)**
    - vs. Dec 4 afternoon: **`35.51×`**

### Monotonic Message-ID Scan (`id=1..60` via `?embed=1`, `2026-12-10T14:05:31Z–14:06:13Z`)

| Msg ID | Role | Posted (UTC) | Views (`Dec 7 10:08Z`) | Views (`Dec 10 14:05Z`) | View Multiple | Edited Badge? | Reactions (`Dec 10 14:05Z` vs. `Dec 7 10:08Z`) |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| `1` | `Channel created` service event | `2026-12-04T06:10:29Z` | — | — | — | No | — |
| `2–8` | Absent (`Post not found`) | *(pre-Post-1 setup)* | — | — | — | — | `7` prior sequential gaps unchanged |
| `9` | Visible **Post 1** (Purpose) | `2026-12-04T06:43:39Z` | `3.6K` | **`7.13K`** | `1.98×` | No | ⭐ **`55` (`+0`)**, 🔥 `207` (`+62`), 👍 `107` (`+57`), ❤️ `79` (`+13`), 🗿 `32` (`+13`) |
| `10` | Visible **Post 2** (3 Gates) | `2026-12-04T09:50:26Z` | `3.61K` | **`7.31K`** | `2.02×` | **No\*** | ⭐ **`47` (`+1`)**, 👍 `389` (`+90`), ❤️ `90` (`+22`), 🔥 `51` (`+6`), 🗿 `29` (`+9`) |
| `11` | Visible **Post 3** (`OFFICIAL NOTICE`) | `2026-12-06T16:15:49Z` | `1.95K` | **`5.7K`** | **`2.92×`** | No | ⭐ **`13` (`+1`)**, 👍 `484` (`+265`), ❤️ `92` (`+45`), 🔥 `26` (`+15`), 😐 `26` (`+15`) |
| `12–60` | **Absent (`Post not found`)** | — | — | — | — | — | **Zero Post 4+ published (`49` absent IDs, `0` HTTP errors)** |

- **Silence on Dec 10:** Despite December 10 being the disavowed fake initiation date (and 3+ days after `@core.aeternum` joined `@arcana`'s Following list), **`t.me/aeternumsecret` has published zero new posts (`id=12..60` all absent)** — no Dec 10 follow-up warning, no `@core.aeternum` announcement, and no early `"Representative"` clue ahead of the announced `Dec 15–20` window.
- **Paid Telegram ⭐ Stars Plateau (`113` → `115`, `+2` / `+1.8%`):** Compared to the `+14` Stars surge during the `13.8 h` Dec 6–7 window, paid Star inflows slowed sharply over the next `75.95 h` (`Post 1 +0`, `Post 2 +1`, `Post 3 +1`).
- **\*Post 2 (`id=10`) Edit-Check Caveat:** Line-by-line diff of `tg_embed_10.html` (`15,244` B, unchanged size) against Dec 7 shows **zero** edit badge or timestamp change (`Dec 4 at 09:50`, `2026-12-04T09:50:26Z`); only `data-view`, rotating CDN avatar URL, views, reactions, and generation-time comment changed. Because content protection still replaces embed bodies with `"Please open Telegram to view this post"`, passive web embeds cannot rule out an in-app body edit if Telegram omits edit badges on restricted embeds.

---

## 2. Four-Account TikTok Network Dec 10 Delta (`VERIFIED`)

Baseline reference: [Accounts/Core-Aeternum](../../Accounts/Core-Aeternum/README.md) (`2026-12-07T10:06:17Z–10:13:41Z`). Full sanitized inventory: [tiktok_4gates_delta_2026-12-10.json](tiktok_4gates_delta_2026-12-10.json).

### Live Profile Metrics & Deltas (`2026-12-10T14:06:14Z–14:06:35Z` vs. `2026-12-07T10:06Z`)

| Field | `@arcana.aeternum` (Black) | `@initium.aeternum` (Red) | `@codex.aeternum` (Gold) | `@core.aeternum` (4th) |
| --- | --- | --- | --- | --- |
| **Followers (`statsV2`)** | **`23,073`** (`+1,818` / `+8.6%`) | **`30,759`** (**`+12,660` / `+70.0%`**) | **`6,025`** (`+1,530` / `+34.0%`) | **`32,346`** (**`-34` / `-0.11%`**) |
| **Following / `friendCount`** | `3` / `3` *(unchanged)* | **`2` / `2`** *(unchanged)* | **`2` / `2`** *(unchanged)* | **`3` / `1`** *(unchanged)* |
| **Hearts (`statsV2`)** | **`118,850`** (`+9,741`) | **`195,368`** (**`+94,135`**) | **`21,604`** (`+5,444`) | `62,903` *(`+0`)* |
| **Likes / Follower Ratio** | `5.1510` | `6.3516` | `3.5857` | `1.9447` |
| **Videos (`statsV2` / `flat`)** | **`62` / `62`** (`+14` new, **`-1` deleted**) | **`52` / `51`\*** (`+14` new, `0` deleted) | **`39` / `39`** (`+11` new, `0` deleted) | **`0` / `0`** *(`+0`)* |
| **`bioLink`** | `null` | `null` | `null` | `null` |
| **Bio Changed Since Dec 7?** | No *(unchanged verbatim)* | No *(empty `""`)* | No *(empty `""`)* | **YES — tags removed** *(see below)* |
| **Active Story (`UserStoryStatus`)** | `0` *(none)* | **`1`** *(`7717392344181509415`)* | `0` *(none)* | **`1`** *(`7717448164801891614`)* |
| **Public Reposts (`hasMore: false`)** | **`1`** *(`+1`, prev `0`)* | `0` *(`0`)* | **`11`** *(`+6`, prev `5`)* | **`6`** *(`+3`, prev `3`)* |

*\*`@initium.aeternum` reports `statsV2.videoCount = 52` (`+15` vs. Dec 7's `37`) while `yt-dlp --flat-playlist` enumerates `51` feed videos (`+14` since Dec 7 `10:13Z`, `0` baseline removals); the `1`-item discrepancy coincides with its active Story or an unlisted/processing item.*

### Key Network Developments (`VERIFIED`)

1. **Follow Graph Remains Asymmetric:** `@initium.aeternum` (`2/2`) and `@codex.aeternum` (`2/2`) **still have not followed `@core.aeternum` back** three full days after `@arcana.aeternum` followed it. Combined 4-account follower sum reached **`92,203`** (`59,857` across the 3 original gates, with `@initium.aeternum` surging past `@arcana.aeternum` behind viral Dec 7–9 clips `7716639958391541031` [`418.3K` views], `7716957058184138023` [`368.5K`], and `7717391733511752999` [`312.0K`]).
2. **`@core.aeternum` Bio Stripped of Gate Mentions & Continued Repost/Story Activity:**
   - Dec 7 bio: `"The page is officially owned by the Aeternum now."` followed by three lines tagging `@Arcana.Aeternum`, `@Initium.Aeternum`, and `@Codex.Aeternum`.
   - Dec 10 bio: **`"The page is officially owned by the Aeternum now."`** (all three `@` gate mentions removed; `nickNameModifyTime` / `uniqueIdModifyTime` unchanged at `2026-12-06T17:49:20Z` / `17:49:44Z`).
   - `@core.aeternum` added `3` Dec 7 reposts (one from each original gate: `@codex` `7716643950903315715`, `@initium` `7716670340641983777`, `@arcana` `7716674889645640974` — total `6`) and posted a fresh active Story **`7717448164801891614`** on **`2026-12-09T23:20:39Z`** (`448` plays, `4` likes, `1440×2560`, silent/no-music `music.id: "0"` `"original sound - Core.Aeternum"`). Visual inspection and `cv2.QRCodeDetector` confirm it is the **exact same gold QR + pyramid Story card** decoding to **`https://t.me/aeternumsecret`** with the **bit-identical `33×33` QR module matrix (`SHA-256: 3b2611bf4a0be5b55d248eed2c136e91c5d1bc978bda009bda0ae01c076c7316`)**.
   - `@initium.aeternum` also refreshed its active Story (**`7717392344181509415`**, `2026-12-09T19:43:55Z`, `6,634` plays, `37` likes): its downloaded `720×1280` JPEG (`294,384` B, `SHA-256: 5f9b524a...4386014e`) is **byte-for-byte identical** to `@initium`'s Dec 6 Story and decodes to the same bit-identical `33×33` QR matrix (`https://t.me/aeternumsecret`).
   - `@arcana.aeternum` added its first-ever public Repost (`0 → 1`): `@codex.aeternum` `7717033592127507715` (`2026-12-08T20:31:45Z`, `"Now or never."`). `@codex.aeternum` expanded its reposts `5 → 11` (`7` `@arcana` + `4` `@initium`; still `0` `@core`).
3. **First Verified Video Deletion on `@arcana.aeternum`:** Diffing all `114` baseline video IDs from Dec 6–7 against Dec 10 `yt-dlp --flat-playlist` captures (`62` + `51` + `39` = `152` listed videos) proves exactly **1 baseline video vanished**: **`@arcana.aeternum` `7716303154966498590`** (`2026-12-06T21:17:25Z`, `"Accept and you shall seek the unseen."`, the 4th Era-3 Spectrogram v2 video, already locally archived on Dec 7). A direct passive `GET` to its URL returned **`webapp.video-detail statusCode: 10204, statusMsg: "status_deleted"`**. All `37` baseline `@initium` and `28` baseline `@codex` videos remain live.
4. **All `14` New `@arcana.aeternum` Uploads Since `2026-12-07T10:13Z`** (full 39-video delta across all 3 active gates in [tiktok_4gates_delta_2026-12-10.json](tiktok_4gates_delta_2026-12-10.json)):

| # | TikTok ID | Upload (UTC) | Dur. | Views / Likes / Cmts | Caption (Verbatim) | Notes |
| --- | --- | --- | ---: | --- | --- | --- |
| 1 | `7717665049883479326` | `2026-12-10T13:22:12Z` | `29 s` | `467` / `57` / `5` | `Accept or Regret.` | Latest Dec 10 upload (clean envelope) |
| 2 | `7717440414684302623` | `2026-12-09T22:50:37Z` | `29 s` | `940` / `47` / `10` | `Its now or never. Do not get left behind.` | Post-`7A-16` clean envelope |
| 3 | `7717404522032762143` | `2026-12-09T20:31:14Z` | `29 s` | `808` / `38` / `10` | `Accept or Regret.` | Matches archived `Transmission-7A-16.mp4` |
| 4 | `7717385486313999646` | `2026-12-09T19:17:22Z` | `29 s` | `676` / `56` / `17` | `Accept or Regret.` | `Azrael` commenter present |
| 5 | `7717338514794351902` | `2026-12-09T16:15:09Z` | `29 s` | `418` / `29` / `5` | `Accept or get left behind.` | `7A-16` run |
| 6 | `7717189405349350686` | `2026-12-09T06:36:30Z` | `29 s` | `1,141` / `76` / `14` | `Accept or Regret.` | `Azrael` commenter present |
| 7 | `7717025655593962765` | `2026-12-08T20:01:02Z` | `29 s` | `963` / `40` / `12` | `Accept or Regret. ` | `7A-16` run (trailing space) |
| 8 | `7716950907560283422` | `2026-12-08T15:11:01Z` | `28 s` | `1,121` / `50` / `15` | `Accept or regret. Follow and check highlight to join and accept.` | Earliest `7A-16` sighting (comment decoded `15:22:53Z`) |
| 9 | `7716714693032725791` | `2026-12-07T23:54:25Z` | `28 s` | `7,633` / `352` / `66` | `Accept or Regret.` | Dec 7 `7A-15` continuation |
| 10 | `7716674889645640974` | `2026-12-07T21:20:12Z` | `26 s` | `1,189` / `37` / `12` | `Accept or Regret.` | Reposted by `@core.aeternum` |
| 11 | `7716655672699424014` | `2026-12-07T20:05:27Z` | `27 s` | `823` / `20` / `2` | `Accept or Regret.` | Dec 7 `7A-15` continuation |
| 12 | `7716624047869578527` | `2026-12-07T18:02:57Z` | `29 s` | `935` / `37` / `5` | `Accept or Regret.` | Dec 7 `7A-15` continuation |
| 13 | `7716593357782306079` | `2026-12-07T16:03:43Z` | `29 s` | `4,568` / `340` / `61` | `Accept or Regret.` | Dec 7 `7A-15` continuation |
| 14 | `7716548426166521119` | `2026-12-07T13:09:26Z` | `29 s` | `2,417` / `167` / `41` | `Accept or Regret.` | First post-Dec 7 upload |

5. **Anonymized Public Comment Scan (`567` comments across `24` Dec 7–10 videos: `14` `@arcana`, `6` `@initium`, `4` `@codex`; `0` usernames saved):**
   - **`0` official-account / creator replies.**
   - Earliest public comment decoding `[TRANSMISSION // 7A-16]` appeared at **`2026-12-08T15:22:53Z`** on `7716950907560283422` (`+11 m 52 s` after upload): *"Protocol: Azrael has been invoked ( the base64) code translated."* Additional `Azrael` decodes appeared on `7717189405349350686`, `7717385486313999646`, and `7717404522032762143`.
   - **`0` mentions** of `@core.aeternum`, `"white envelope"`, `"October 10"`, `"$10,000"`, `"Bund der Perfektibilisten"`, or any Dec 10 copycat `@handle`. Unofficial fan Discord invite links appeared across multiple threads (all invite codes redacted as `discord.gg/[REDACTED]`; zero servers joined). One comment on `7716950907560283422` referenced uninvolved third-party artist `@aras4rt`.

---

## 3. Infrastructure Radar, Certificate Transparency & `EQZn...moon` Tx #8 (`VERIFIED`)

Full structured data: [targeted_infra_and_copycat_2026-12-10.json](targeted_infra_and_copycat_2026-12-10.json). Verbatim LF tool logs: [infra_radar_2026-12-10.txt](infra_radar_2026-12-10.txt) and [solana_token_check_2026-12-10.txt](solana_token_check_2026-12-10.txt).

### A. Domain DNS, RDAP & TLS Sweeps (`408` Cumulative Domains, `155` RDAP — `0` Campaign Matches)

| Sweep Scope | Domains (DNS) | Live DNS | RDAP Checked | Unreg. (`404`) | Assessment |
| --- | ---: | ---: | ---: | ---: | --- |
| **Baseline `infra_radar.py`** (`19` bases × `12` TLDs) | `228` | `4` | `80` | `76` | Unchanged vs. Dec 7 (`aeternum-society.com`, `aeternumsociety.com`, `codexaeternum.com`, `codexaeternum.io` — all pre-campaign). Only TLS delta: unrelated `codexaeternum.com`'s 90-day Let's Encrypt cert (`2026-09-09`) expired `2026-12-08`. |
| **Targeted `coreaeternum` re-check** (`5` bases × `12` TLDs) | `60` | `4` | `25` | `21` | Unchanged vs. Dec 7 (`coreaeternum.com`/`.org` `2013-08-28`, `aeternumcore.com` `2025-08-04`, `aeternumcore.io` `2026-09-06` — all pre-campaign). |
| **Targeted `aeternumcouncil` re-check** (`2` bases × `12` TLDs) | `24` | **`0`** | `10` | `10` | `100%` NXDOMAIN / RDAP `404`. |
| **NEW `Azrael` / `protocolazrael`** (`8` bases × `12` TLDs)\* | `96` | **`0`** | `40` | `40` | `100%` NXDOMAIN / RDAP `404` (`0` campaign domains). |
| **Total Dec 10 Coverage** | **`408`** | **`8`** *(all pre-campaign)* | **`155`** | **`147`** | **Zero campaign-linked domains.** |

*\*Azrael bases: `azraelaeternum`, `azrael-aeternum`, `aeternumazrael`, `aeternum-azrael`, `protocolazrael`, `protocol-azrael`, `azraelprotocol`, `azrael-protocol` across `.com`, `.xyz`, `.org`, `.net`, `.io`, `.gg`, `.co`, `.site`, `.app`, `.club`, `.shop`, `.vip` (RDAP on `.com`/`.net`/`.org`/`.io`/`.xyz`).*

### B. Exact-Domain CertSpotter CT (`10 / 10` `HTTP 200`, Clean Stop at `HTTP 429` on #11)

- **`0` issuances (`HTTP 200`)** on `9` candidate domains: `aeternumsecret.com`, `arcanaaeternum.com`, `coreaeternum.com`, `coreaeternum.xyz`, `coreaeternum.io`, `aeternumcouncil.com`, `aeternuminitiation.com`, `azraelaeternum.com`, `azraelaeternum.xyz`.
- **`6` issuances (`HTTP 200`)** on positive control **`coreaeternum.org`** (latest `not_before` `2026-10-31T00:35:49Z`, unchanged).
- Query #11 (`protocolazrael.com`) returned **`HTTP 429 Too Many Requests`**; probing stopped cleanly with zero retry bypass.

### C. Multi-Chain Tokens & Unofficial Solana `ARCANA` (`EQZn...moon`) Tx #8

- **New Token Sweeps:** Zero new campaign tokens across DexScreener (`core.aeternum`, `coreaeternum`, `aeternumcouncil`, `7A-15`, `7A-16`, `azrael.aeternum`, `azrael aeternum`, `protocol azrael`) and Solana Jupiter Lite API (`0` matches on every new query; `azrael aeternum` on DexScreener matched only existing `EQZn...moon`, while `protocol azrael` returned `30` generic unrelated `protocol` tokens).
- **On-Chain Delta — Lifetime Tx #8 on Unofficial `ARCANA` (`EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon`; baseline in [On-Chain-Audit.md](../../../Case-File/On-Chain-Audit.md)):**
  - At **`2026-12-10T08:51:28Z`** (slot `479738860`, signature `HZqmorLWsKJnJtaBAhuJ32mFcyngCwZhN83ZM6aRYrhjSHHANTohrKPKTRCZJB9moHn7wXXQUbNhgVPWbMxib9J`, status `ok`, fee `62,215` lamports), a **second retail holder executed a full exit** via Jupiter v6 (`JUP6...`) -> Meteora DBC (`dbcij3...`, pool `EMtgGErzCbYxBPedzmGG6KWEa4dG2SetzsrPxEtsveZi`; retail wallet addresses omitted per privacy rules).
  - **Tokens returned to curve:** **`2,775,411.440918 ARCANA`** (`0.2775%` of 1B supply; curve vault `994,619,710.182683 → 997,395,121.623601 ARCANA`, leaving only `2,604,878.38 ARCANA` [`0.2605%`] outside the bonding curve) and closed their token account.
  - **USDC vault delta (`EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`):** Curve USDC vault dropped **`27.226631 → 13.308571 USDC`** (**`-13.918060 USDC` gross curve outflow, `-51.1%`!**): seller received **`12.928061 USDC` net** + **`0.989999 USDC`** protocol fee.
  - **Aggregator staleness note:** Jupiter Lite API updated `holderCount` **`5 → 4` (`-1`)**, `priceBlockId=479738860`, `usdPrice=$0.000005039`, `mcap=$5,038.95`, and `stats24h.sellVolume=$13.99` (DexScreener shows `1` sell, `volume.h24=$13.98`, `fdv=$5,039.97`), **yet Jupiter's cached `liquidity` field remained stale at `$27.04`** (and `topHoldersPercentage=0.538%`) even though authoritative Solana RPC confirms only **`13.308571 USDC`** remains in the curve vault. Remains an unofficial, near-empty ticker-squat (no financial endorsement).

---

## 4. Passive Dec 10 Copycat, Azrael Handle & Storefront Probes (`VERIFIED` negative)

Context from companion forensic analysis ([Accounts/Dec-10-Copycat](../../Accounts/Dec-10-Copycat/README.md)): the user-captured Dec 10 fraudulent video (`18m 56.40s`, MP4 `creation_time: 2026-12-10T05:00:48Z`) shows a static sealed white/cream-parchment envelope with a burgundy 8-pointed starburst wax seal (matching commenters' `"knockoff white"` reports) and pairs a generic AI-TTS `"October 10th"` Bitcoin script with a spliced `"$10,000 / secret code / DM me personally on TikTok / meet me on the other side"` voice pitch — containing **zero** embedded `@handle`, Telegram link, QR code, domain, checkout URL, or wallet address.

- **New Passive TikTok Handle Probes (`24` handles — cumulative `75` with Dec 6's `51`):**
  - **`8` Azrael variants** (`@azrael.aeternum`, `@aeternum.azrael`, `@protocol.azrael`, `@azrael.protocol`, `@azraelaeternum`, `@protocolazrael`, `@protocol_azrael`, `@azrael_aeternum`): `7` not found (`statusCode: 10221`); **`1` existing pre-campaign unrelated** (`@protocolazrael`, created `2025-04-20T02:06:16Z`, `499` followers, `7` videos — pre-campaign Russian/Belarusian account; display name, bio, and private Telegram invite omitted per OPSEC rules).
  - **`16` Dec 10 / white-envelope / Oct 10 variants** (`@alba.aeternum`, `@solis.aeternum`, `@aurora.aeternum`, `@aeternum.white`, `@white.envelope`, `@the.white.envelope`, `@dec10.aeternum`, `@december10.aeternum`, `@aeternum.dec10`, `@aeternum.10dec`, `@october10.secret`, `@the.society.aeternum`, `@aeternum.init`, `@aeternum.initiation10`, `@stella.aeternum`, `@aeternum.lux`): `15` not found (`statusCode: 10221`); **`1` existing pre-campaign unrelated** (`@aeternum.lux`, created `2026-09-29T00:25:23Z`, `3` followers, `0` videos, empty bio).
- **New Passive Telegram Handle Probes (`24` handles — cumulative `168` with Dec 6's `119` & Dec 7's `25`):**
  - **`10` Azrael variants:** **`0 / 10` registered** (`100%` unregistered).
  - **`14` Dec 10 / white-envelope / Oct 10 variants:** `12` unregistered; **`2` existing unrelated** (`@october10th` empty-description personal account, display name redacted; `@theotherside10` `2`-sub channel created `2024-12-09T19:30:52Z`, 2 years pre-campaign).
- **Storefronts & Telegram Directories (`2026-12-10T14:11Z`):** **`0`** indexed pages matching `aeternumsecret`, `core.aeternum`, `arcana.aeternum`, or `protocol azrael` across `whop.com`, `linktr.ee`, `carrd.co`, `gumroad.com`, `skool.com`, `beacons.ai`, and `patreon.com`; **`0`** directory listings for `aeternumsecret` on `tgstat.com`, `telemetr.io`, `combot.org`, `tlgrm.eu`, or `lyzem.com`.

---

## 5. Community OSINT Delta (`2026-12-07 10:16Z` → `2026-12-10 14:14Z`)

Full anonymized audit: [google_doc_and_reddit_delta_2026-12-10.json](google_doc_and_reddit_delta_2026-12-10.json).

### A. Public Community Tracker Google Doc (`VERIFIED` unchanged)

- **TXT export (`2026-12-10T14:06:18Z`, `HTTP 200`):** **`5,758` bytes**, UTF-8 with BOM + CRLF, `5,752` raw chars (`5,677` LF-normalized without BOM), `75` lines, **SHA-256 `22c55bf893480c091a424f1dcd2edb1235b0b05abbf7cff0a098c94a3ecda8d5` — exact byte-for-byte match vs. Dec 6 & Dec 7 (`0`-char delta)**.
- **HTML export (`2026-12-10T14:06:19Z`, `HTTP 200`):** `19,459` bytes (`+24` B vs. Dec 7 solely from dynamic CSS class numbering); **`0` `href`, `0` `<img>`, `0` comment anchors**.

### B. Arctic Shift Reddit Archive Delta (`r/ArcanaAeternum` & `r/ARG`)

Direct Reddit endpoints remain blocked (`HTTP 403` `new.json`, `HTTP 404` `.rss`, checked `2026-12-10T14:06:20Z`; zero bypass).

- **`r/ArcanaAeternum` Totals (`100%` Archive Coverage):**
  - Posts: `8` → **`9`** (**`+1` new post** since `2026-12-07T10:16Z`).
  - Comments: `30` → **`31`** (**`+1` new comment**, matching `sum(num_comments) = 31` across all `9` posts).
  - Subreddit subscribers (from `1yg4ja4` metadata): `11` → **`15`**.
  - Unique contributors: **`7`** (`contrib_1`–`contrib_7`, exact 1-to-1 bijection preserved from Dec 6 & Dec 7; `40` total items = `contrib_1: 3, contrib_2: 13, contrib_3: 6, contrib_4: 10, contrib_5: 1, contrib_6: 4, contrib_7: 3`).
- **New `r/ArcanaAeternum` Items (`VERIFIED` archive records):**
  1. **`post:1yg4ja4` (`2026-12-08T18:28:40Z`, `contrib_3`, score `4`, `0` comments):** Title **`"Newest transmission 7a-16"`**, body **`"Translates to protocol Azreal has been invoked"`** *(note community typo `"Azreal"` vs. exact Base64 `"Azrael"`)*. Independently corroborates that `[TRANSMISSION // 7A-16]` debuted on Dec 8 (matching the `2026-12-08T15:22:53Z` public TikTok comment on `@arcana.aeternum` `7716950907560283422`).
  2. **`cmt:19trrmies17ol` (`2026-12-07T16:13:09Z`, `contrib_1`, on `1yel9hd`):** Body **`"Pinned!"`** — subreddit founder `contrib_1` stickied `contrib_7`'s unofficial community Discord thread (`1yel9hd` `stickied: true`; invite code redacted, server not joined).
- **Negative Keyword Checks Across All `40` `r/ArcanaAeternum` Items:** **`0` hits** for `@core.aeternum`, `7A-15`, `"Bund der Perfektibilisten"`, `"October 10"`, `"$10,000"`, `"white envelope"`, or `"IG riddle"`. Alleged TikTok DM (`cmt:19ton7bzvrurl`) remains text-only (`UNVERIFIED`).
- **`r/ARG` Delta & API Limits:**
  - `14` `r/ARG` posts (`2026-12-07T13:39:13Z` – `2026-12-10T03:51:06Z`) and `19` `r/ARG` comments (`2026-12-07T13:39:13Z` – `2026-12-10T03:15:58Z`, `retrieved_on` through `2026-12-10T06:39:07Z`): **`0` campaign hits** (one `"Dec 10"` hit, `1yg18h3`, is an unrelated `$15,000` lighthouse-keeper ARG *"The Snagged Hunt"*).
  - `r/ARG` thread `1yd1od6` checked via `/api/posts/ids`: `num_comments` remains **`4`** (unchanged since Dec 6).
  - Transparent limitation: broad unfiltered Arctic Shift scans and body-keyword searches returned `HTTP 422` (*"Timeout. Maybe slow down a bit"*) and were respected cleanly; `sort=desc&limit=15`, `after=1796638560`, and `/api/posts/ids` succeeded cleanly (`HTTP 200`), corroborated by `site:reddit.com/r/ArcanaAeternum` web-index search confirming no unarchived posts.
- **Public Web-Index Disambiguations (`8` queries):** Zero external pages linked to the Dec 10 white-envelope `"$10,000 / October 10"` video, `"Protocol: Azrael"`, or `"Bund der Perfektibilisten"` (filtered false positives: TikTok 100-Envelope `$10,000` cash-stuffing challenge, boy band *December 10*, DC *Batman: Knightfall* Azrael protocols, and historical 1776 Bavarian Illuminati / Adam Weishaupt references).
