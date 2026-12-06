# Evidence Drop — Third-Party Asset Provenance Audit (`2026-12-06`)

**Capture window:** `2026-12-06T20:20Z` – `2026-12-06T20:40Z`  
**Scope:** Independent provenance investigation of two open questions in `Case-File/Clues-And-Transmissions.md`:
1. **§4 — Bullet-ricochet clip range numbers & target chest symbol** (native 3D source texture vs. `@arcana.aeternum` edit).
2. **§9 — `aras4rt` *"Secrets of Giza"* spiral-mask frame** (native to third-party Higgsfield AI video vs. added Society rank symbol).

> [!NOTE]
> **Uninvolved source creators & copyright hygiene:** Both **Zack D. Films** (`@zackdfilms`) and **`aras4rt`** (`@aras4rt`) are treated strictly as **uninvolved third-party source creators** (zero evidence linking either creator to operating Arcana Aeternum; no contact/DMs, no doxxing). All raw third-party videos and full screenshots remain strictly local inside the gitignored `ignored/swarm-provenance/` directory. Only **four minimal fair-use forensic comparison crops** (`3.0%–8.5%` of source frame area, plus a subtracted overlay residual) are committed here, each stripped to bare `IHDR`/`IDAT`/`IEND` PNG chunks (`0` `EXIF`/`XMP`/`tEXt`/`iTXt`/`zTXt`/`pHYs`/`tIME` metadata chunks). No CAPTCHAs, anti-bot challenges, or login walls were bypassed.

---

## Executive Verdicts

| Open Question | Verdict | Tag | Summary |
| --- | --- | --- | --- |
| **1a. Range-board strings** (`8432 · P10325023 · 01`, `2B · 10325011`, `10325023 · 01`) | **FALSE LEAD — Native to source animation** | `VERIFIED` | Present verbatim as a tiled 4-line hyphenated white stencil (`8432 - P10325023 - 01` repeated twice, `2B - 10325011`, `10325023 - 01`) on every wooden overhead safety baffle in **Zack D. Films'** original 4K YouTube Short `XlN1Ms4T6NU` (`2026-11-27T20:30:27Z`), **18 h 26 m 15 s before** `@arcana.aeternum` reposted it (`7713236222688152845`, `2026-11-28T14:56:42Z`). Zero added text (`ROI r = 0.98025`). |
| **1b. Shooting-target chest "eye-in-a-triangle"** | **FALSE LEAD — Native anatomical scoring graphic (not an eye)** | `VERIFIED` | Present natively in Zack D. Films' 4K source `XlN1Ms4T6NU` (`target ROI r = 0.95149` at `f#180`, `r = 0.94834` at `f#210`). At 4K resolution, it is a **standard tactical anatomical vital-zone silhouette** (equilateral thoracic triangle labeled **`8`** at each vertex over stylized lungs/trachea + circular **`10`**-point heart ring + **`10`** head ocular box + **`6`** abdominal box + five **`C-4`** waist pouches). Only at low resolution / background blur does the `8`-triangle + `10`-circle resemble an eye-in-a-triangle. |
| **1c. Bonus — §2 Gold-masked figure in bullet clip** | **Confirmed additive overlay (8th audited clip)** | `VERIFIED` | Frame-aligned subtraction `4× max(arcana − zdf, 0)` cleanly isolates `@arcana.aeternum`'s center-top gold-masked portrait across `t = 3–9 s` (water tower at `f#120`, target baffle with crimson tie falling across the charcoal silhouette's head box at `f#210`, safety barrier at `f#270`), explaining both Dec 4 community sightings (*"behind the water tower, and on a distant target board"*). |
| **2a. `@aras4rt` makes `@higgsfield.ai` mythology reels** | **Confirmed independent creator portfolio** | `VERIFIED` | Independently verified via a publicly archived Instagram Reel (`instagram.com/reel/Dc5zCC7IoCI/`, Sept 5, 2026, `105K likes`, archived `2026-11-20T05:20:46Z` on `tw-rl.com`, card `78575`): `"mythology / made with @higgsfield.ai"` (different video — B&W horned warrior in stormy ocean whirlpool — **not** *Secrets of Giza*), plus YouTube visualizer credit (`uLebtP4skxQ`: `"AI Visuals by @aras4rt"`). |
| **2b. Multi-frame 3D consistency of spiral mask in Dec 4 Highlights** | **Consistent with native video subject (no 2D paste seam)** | `VERIFIED` | Inspecting both archived Dec 4 TikTok Highlight screenshots (`NOTICE` `i.redd.it/8r3amoiv2m5i1.png` and `JOIN` `i.redd.it/xt0ixektem5i1.png`, QR decoded to `https://t.me/aeternumsecret`) shows the **exact same 4-coil concentric forehead spiral mask** rendered across **two distinct 3D camera angles and scales** with matched warm lantern specular reflections, soft hood edges, and background-crowd occlusion. |
| **2c. Direct verification inside `@aras4rt`'s original *"Secrets of Giza"* reel** | **PLATFORM-BLOCKED (Instagram login wall)** | `UNVERIFIED` *(attribution itself remains `COMMUNITY-REPORTED`)* | Direct attribution to `@aras4rt` / *"Secrets of Giza"* originates from a single Dec 4 `r/ArcanaAeternum` post (`1yd01ql`, `2026-12-04T21:32:51Z`). The original reel could **not** be retrieved unauthenticated (`instagram.com/aras4rt/` serves `httpErrorPage`; `yt-dlp` fails; `0` off-Reddit indexed matches for `"aras4rt" "secrets of giza"`). Exact block log below. |

---

## Committed Artifacts & SHA-256 Checksums

All four PNG files contain strictly critical chunks (`['IDAT', 'IEND', 'IHDR']`) with **zero ancillary metadata chunks** (verified via Python PNG chunk parser and cross-checked with PowerShell `Get-FileHash -Algorithm SHA256`).

| File | Dimensions | Bytes | SHA-256 | Source Area / Description |
| --- | --- | ---: | --- | --- |
| [bullet_board_stencil_diff_f0180.png](bullet_board_stencil_diff_f0180.png) | `1640×384` | `388,259` | `d3323919e53bb4e66c4218e4c9fa3460ecd7c33a79b45f4c1685e956d0bdd2d2` | Tight crop (`8.5%` of frame) of overhead wooden range baffle at `t = 6.00 s` (`f#180`): Zack D. Films 4K \| `@arcana.aeternum` 1080p \| `4× \|Arcana − Orig\|` |
| [bullet_target_chest_diff_f0180_f0210.png](bullet_target_chest_diff_f0180_f0210.png) | `1280×1048` | `1,531,014` | `2ca640f227e0c3f44ba9cb61944446cd58cd4eee6d56f3086b5ff41e12604b13` | Two-row tight crop of olive (`f#180`, `4.4%` area) and charcoal (`f#210`, `6.1%` area) target silhouettes: Original 4K \| `@arcana.aeternum` \| `4× max(Arcana − Orig, 0)` |
| [bullet_overlay_residual_control.png](bullet_overlay_residual_control.png) | `1160×540` | `778,660` | `17357813703c03ab415078be3b2bffe66cb3b12323c3a97b392f9f7cd4c2a6d9` | Positive-control `4× max(Arcana − Orig, 0)` subtracted residual crops (`f#120`, `f#210`, `f#270`) isolating `@arcana.aeternum`'s gold-masked figure overlay |
| [highlight_spiral_mask_detail_crop.png](highlight_spiral_mask_detail_crop.png) | `610×518` | `219,493` | `b7e4e9d148b7dbbecc125381e5fd1aabaaeb0edac0ab410550d7486e3ac388af` | Minimal mask-only comparison crop from Dec 4 `NOTICE` (`3.00%` area) vs. `JOIN` (`3.53%` area) Highlights (status bars, clocks, and full artwork excluded) |

---

## 1. Bullet-Ricochet Source Provenance (`VERIFIED`)

### Source vs. Repost Timeline

| Role | Platform / Handle | Video ID & URL | Upload Timestamp (UTC) | Format Inspected | Stream / Container Notes |
| --- | --- | --- | --- | --- | --- |
| **Original Source** | YouTube Shorts — **Zack D. Films** (`@zackdfilms`, `UCvz84_Q0BbvZThy75mbd-Dg`) | `XlN1Ms4T6NU` — *"The Stray Bullet That Changed Direction 😰"* ([link](https://www.youtube.com/shorts/XlN1Ms4T6NU)) | **`2026-11-27T20:30:27Z`** (`1795811427`) | `401+140-19` (`2160×3840`, `30.0026 fps`, AV1 + AAC, `31 s`, `922` frames) | `31,374,773` views at capture; depicts a fatal outdoor-range accidental second shot skimming an indoor ceiling tile |
| **Reposted Edit** | TikTok — **`@arcana.aeternum`** | `7713236222688152845` — *"Codename Invoked. Accept or Regret."* ([link](https://www.tiktok.com/@arcana.aeternum/video/7713236222688152845)) | **`2026-11-28T14:56:42Z`** (`1795877802`) — **`+18 h 26 m 15 s`** (`+66,375 s`) later | `bytevc1_1080p_1101608-0` (`1080×1920`, `30.0000 fps`, HEVC + AAC, `31 s`, `939` frames, unwatermarked) | `10,700` views / `408` likes / `74` comments / `14` reposts at capture; `vid:v12044gd0000dc5ek3fog65mrsm08mv0`, `vid_md5: 721b1f8a60a89492c945c9a0a26f2491`, `aigc_info={"aigc_label_type":0}`, `encoder=Lavf58.76.100` |

*(Note: `@arcana.aeternum` cuts off Zack D. Films' animation across a `~12–17 s` crossfade at subtitle `"and struck"` — before the ceiling tile and boy — transitioning into the black wax-sealed envelope with the earlier gold cursive **`January 1st, 8pm GMT`** invitation and faint transmission footer; independently identified as the first `[TRANSMISSION // 7A-14]` upload.)*

### 1a. Overhead Range-Board Numbers (`VERIFIED` — Native 3D Texture)

![](bullet_board_stencil_diff_f0180.png)

In native 4K frames of Zack D. Films' `XlN1Ms4T6NU` (`t = 6.00 s` `f#180`, confirmed again on oblique close-up `t = 8.00 s` `f#240` and repeated identically on distant baffles in `f#15`, `f#180`, and `f#210`), **every** wooden overhead safety baffle carries the exact same tiled 4-line white stencil texture:

```text
8432 - P10325023 - 01
8432 - P10325023 - 01
2B - 10325011
10325023 - 01
```

- **Correction to tracker transcription:** Line 1 is **duplicated verbatim** on Line 2, and separators are **hyphens (`-`)**, not middots (`·`). Every character matches the strings logged in the Dec 4 community tracker (`8432 · P10325023 · 01, 2B · 10325011, 10325023 · 01`).
- **Frame-aligned diff (`f#180` -> `f#180`, 0-frame lag):** Comparing downscaled 4K (`INTER_AREA` to `1080×1920`) against unwatermarked TikTok 1080p across the displayed stencil ROI (`x = 0.49–0.99, y = 0.05–0.22`) yields **`r = 0.98025`**, `MAE = 12.93 / 255`. The `4× |Arcana − Orig|` panel shows **zero added or altered digits** — only thin edge-ringing from HEVC recompression plus a faint broad vertical brightening from `@arcana.aeternum`'s additive portrait overlay wash.
- **Verdict:** **Not an Arcana Aeternum cipher or clue.** The numbers are stock/native 3D plywood-baffle stencil art in Zack D. Films' animation.

### 1b. Shooting-Target Chest Graphic (`VERIFIED` — Native Anatomical Scoring Zones, Not an Eye)

![](bullet_target_chest_diff_f0180_f0210.png)

Native 4K inspection of both the olive foreground silhouette (`f#180`, `t = 6.00 s`) and charcoal foreground silhouette (`f#210`, `t = 7.00 s`) in Zack D. Films' `XlN1Ms4T6NU` shows **identical white line-art** representing a masked tactical range target holding a detonator:

- **Head zone:** Trapezoidal cranial/ocular scoring box labeled **`10`**.
- **Upper chest ("triangle"):** Stylized **lungs and trachea** overlaid by an equilateral **thoracic scoring triangle labeled `8`** at all three interior corners (top-left near apex, bottom-left, bottom-right).
- **Center of triangle ("eye"):** A **circular heart/aorta scoring zone labeled `10`** overlapping an anatomical heart outline — **not** an Eye of Providence / eye-in-a-triangle.
- **Lower torso:** Rectangular abdominal scoring box labeled **`6`** (top and bottom) over stylized intestines, crossed by **five waist pouches labeled `C-4`** *(all five pouches visible in full on Row 1 `f#180`; Row 2 `f#210` tight crop meets the upper half of the pouches — full `C-4` labels verified in uncropped local 4K extract `ignored/swarm-provenance/frames/crops/target_7.0s.png`)*.
- **Why observers mistook it for an eye-in-a-triangle:** On the smaller/blurred rear silhouettes visible behind both foreground targets (upper-right of Row 1 & Row 2) — and on compressed `576×1024` mobile TikTok playback — the crisp white `8`-triangle enclosing the `10`-point heart circle blurs into a shape visually reminiscent of an eye inside a pyramid.
- **Frame-aligned diff (`0`-frame lag):** `f#180` olive target ROI (`x = 0.37–0.63, y = 0.42–0.59`) **`r = 0.95149`** (`MAE = 12.06/255`, `mean = +10.02`); `f#210` charcoal target ROI (`x = 0.36–0.65, y = 0.38–0.59`) **`r = 0.94834`** (`MAE = 10.85/255`, `mean = +7.88`). **Zero** eye graphic was added to any target chest.

### 1c. Full-Frame Registration & Positive Control (`VERIFIED`)

![](bullet_overlay_residual_control.png)

To confirm the pixel subtraction reliably detects genuine edits made by `@arcana.aeternum`, full-frame registration was run across `t = 3.0–9.0 s` (`0`-frame lag throughout):

| Timestamp | ZDF Frame | Arcana Frame | Full-Frame `MAE` (`/255`) | Full-Frame `mean(arc − zdf)` | Full-Frame Pearson `r` | Notable Region in `4× max(arc − zdf, 0)` |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `03.00 s` | `#90` | `#90` | `4.32` | `+3.80` | `0.99652` | Faint center-top gold-masked portrait beside water tower |
| `04.00 s` | `#120` | `#120` | `4.85` | `+4.37` | `0.99421` | Gold-masked portrait overlapping water-tower truss (*Panel 1 above*) |
| `05.00 s` | `#150` | `#150` | `6.83` | `+6.48` | `0.99316` | Gold-masked portrait brightening behind flying bullet |
| `06.00 s` | `#180` | `#180` | `9.32` | `+8.05` | `0.98325` | Red tie / white shirt edge just right of olive target's head; board & chest unmodified |
| `07.00 s` | `#210` | `#210` | `5.18` | `+2.87` | `0.98603` | Portrait across distant target baffle; crimson tie falls directly across charcoal target head box (`MAE = 18.90`, `mean = +18.32`, `r = 0.91498`, *Panel 2 above*) |
| `08.00 s` | `#240` | `#240` | `2.72` | `+0.42` | `0.99610` | Near-zero diff on oblique baffle stencil; faint horizontal flare band |
| `09.00 s` | `#270` | `#270` | `5.54` | `+3.94` | `0.98781` | Full gold-masked portrait isolated on dark brown safety barrier (`overlay ROI: MAE = 12.60, mean = +12.34, r = 0.88381` vs. `clean lower ground: MAE = 2.98, mean = +0.14, r = 0.99676`, *Panel 3 above*; note portrait renders larger/brighter at `f#270` than at `f#120`/`f#210`) |

### Ruled-Out Bullet Clips (Visually Inspected)

- **Zack D. Films `OtM2LsHaPbY`** (*"Bullet Ricochet Myth 🤔 (explained)"*, `2024-07-27`, `28 s`): blue 3D grid room + protractor demonstration; no outdoor range, boards, or silhouettes.
- **Zack D. Films `2tOYnxhwsDk`** (*"The Bullet That Landed Under Her Pillow 😵"*, `32 s`): indoor bedroom, destroyed purple/white gaming PC, and neighbor's dog accidentally firing a handgun; no outdoor range.
- **`@arcana.aeternum` `7711910023038766350`** (`2026-11-25T01:09:55Z`, playlist index `#36`): elephant-shooting survival clip (`"The elephant was shot in the head / missed his kill zone"`); predates `XlN1Ms4T6NU` by 2 days; no outdoor shooting range.

---

## 2. `aras4rt` *"Secrets of Giza"* & Spiral-Mask Provenance

### 2a. Multi-Frame Visual Audit of Archived Dec 4 TikTok Highlights (`VERIFIED`)

Via the public Arctic Shift archive of `r/ArcanaAeternum` post `1yd01ql` (`2026-12-04T21:32:51Z`, *"Latest image"*), both Dec 4 TikTok Highlight screenshots were retrieved into `ignored/swarm-provenance/` and inspected visually:

- **`NOTICE` Highlight** (`https://i.redd.it/8r3amoiv2m5i1.png`, `1220×2712`, labeled `NOTICE · 6h ago`): states only three official Invitation Envelopes exist (`Gold. Red. Black.`). Lower background depicts hooded, black-robed figures in metallic gold masks standing at night before a warm-lit stepped pyramid lined with glowing lanterns.
- **`JOIN` Highlight** (`https://i.redd.it/xt0ixektem5i1.png`, `1179×2556`, labeled `JOIN · 11h ago`): displays a gold-on-black QR code above `https://t.me/aeternumsecret`. Thresholding and inverting the gold-on-black matrix (`cv2.threshold(gray, 80, 255, cv2.THRESH_BINARY_INV)` + `cv2.QRCodeDetector`) decodes verbatim to **`https://t.me/aeternumsecret`** (`VERIFIED`). Lower background shows a closer shot of the same pyramid, lantern line, and hooded masked figures, with the spiral-engraved mask cropped at the far-right frame edge.

![](highlight_spiral_mask_detail_crop.png)

Comparing the minimal mask-only crops (`3.00%` of `NOTICE`, `3.53%` of `JOIN`) establishes (`VERIFIED` in the two screenshots):
1. **Same physical 3D mask geometry:** Both frames show the exact same **four concentric forehead spiral coils** (large upper-right coil above the left brow arch, medium upper-center coil, topmost crown coil beneath the hood hem, and left-temple coil above the right brow arch), identical brow/nose-bridge seam, micro-pitted bronze-gold specular texture, and curving cheek scroll beneath the lower eyelid.
2. **Two distinct camera angles & distances:** In `JOIN`, the mask appears ~`2×` closer in tighter profile on the right edge, overlapping a separate smooth-masked background figure standing behind its jaw, against warm out-of-focus pyramid stone blocks. Lighting reflections, color temperature, shadow falloff, film grain, and black-hood drapery match the adjacent smooth gold masks seamlessly.
3. **Forensic implication:** The spiral mask behaves as a **native 3D subject inside two separate frames of the same underlying AI-generated video**, completely unlike `@arcana.aeternum`'s crude flat `Screen`-blended static portrait used in TikTok videos. However, **because the source video itself is blocked behind Instagram's login wall (see §2c), we cannot conclusively prove `100%` that the spiral mask originates inside `@aras4rt`'s unmodified original reel** — it remains **strongly consistent** with a native AI-video frame while its direct source-reel verification stays **`UNVERIFIED`**.

### 2b. Independent Verification of `@aras4rt`'s Higgsfield AI Portfolio (`VERIFIED` — Different Reel)

- **Archived public mirror (`tw-rl.com` card `78575`):** `https://tw-rl.com/ig-gwpxmwwwc29xogfkztbv/` (WordPress `date_gmt: 2026-11-20T05:20:46Z`; MP4 `Last-Modified: Fri, 20 Nov 2026 06:20:51 GMT` — **14 days prior** to Arcana Aeternum's Dec 4 Highlight) archives **`https://www.instagram.com/reel/Dc5zCC7IoCI/`**, titled *"Posted by aras4rt"* with caption `"mythology made with @higgsfield.ai"`.
- **Passive Instagram single-reel `og:` check:** An unauthenticated HTTP GET to `https://www.instagram.com/reel/Dc5zCC7IoCI/` returned `HTTP 200` with `og:title`: `aras on Instagram: "mythology\n\nmade with @higgsfield.ai"` and `og:description`: `105K likes, 185 comments - aras4rt on September 5, 2026: "mythology\n\nmade with @higgsfield.ai".`
- **Visual content check (negative for Giza):** Inspecting the 2-fps contact sheet of `aras4rt_Dc5zCC7IoCI_twrl.mp4` (`960×720`, `24.000 fps`, `337` frames, `14.04 s`) confirms it shows a **monochrome horned warrior plunging a sword into a stormy ocean whirlpool struck by lightning** — **NOT** *"Secrets of Giza"*.
- **Additional public credit:** YouTube music visualizer `uLebtP4skxQ` (*LOSHGUN — GÖZLERİM ARIYOR*) independently credits `"AI Visuals by @aras4rt"`.
- **Disambiguation (false positives excluded):** Do **not** conflate `@aras4rt` with unrelated Higgsfield AI contest entrant `@araarush` (*"JUST BEGINNING"*, `higgsfield.ai/contests/make-your-action-scene/submissions/0ae3498d-...`), Egyptian action short *"MAHES"* by `@leonine` (`.../b43045b6-...`), or *"The Mask"* by `The Invented Wild` (`youtube.com/watch?v=395GdVIgGXk`, `2026-11-20`).

### 2c. Origin of the Attribution & Complete Platform-Block Log (`COMMUNITY-REPORTED` / `UNVERIFIED`)

- **Primary attribution source (`COMMUNITY-REPORTED`):** All public mentions of `@aras4rt` + *"Secrets of Giza"* trace back to **one** `r/ArcanaAeternum` post (`1yd01ql`, `2026-12-04T21:32:51Z`, Arctic Shift archive) posting the `NOTICE` screenshot and stating the image came from an Instagram video titled *"secrets of Giza"* made with Higgsfield AI by `aras4rt` — with **no direct Instagram Reel URL or shortcode attached** in the post or comments.

| Target / Source Checked | Exact URL / Query | Passive Result (`2026-12-06T20:20–20:40Z`) |
| --- | --- | --- |
| Instagram profile HTML | `https://www.instagram.com/aras4rt/` | `HTTP 200` (`613,836` B) unauthenticated error-page shell (`"pageID":"httpErrorPage"`, `<title>Instagram</title>`, `0` posts/shortcodes, `giza` count `0`) — login-gated |
| Instagram via `yt-dlp` (`2025.10.22`) | `yt-dlp --flat-playlist https://www.instagram.com/aras4rt/` | `WARNING: functionality for this site has been marked as broken` / `ERROR: [instagram:user] aras4rt: Unable to extract data` |
| Instagram known-reel embed | `https://www.instagram.com/reel/Dc5zCC7IoCI/embed/` | `HTTP 200` (`613,833` B), empty `<title>Instagram</title>`, `og=[]` |
| Open-web search (excluding Reddit) | `"aras4rt" "secrets of giza" -reddit` | **0 results** (no off-Reddit indexed reel shortcode or mirror) |
| Wayback Machine CDX | `https://web.archive.org/cdx/search/cdx?url=instagram.com/aras4rt*&output=json&limit=20` | `HTTP 503 Service Unavailable` |
| Direct Reddit JSON / RSS / HTML | `reddit.com/r/ArcanaAeternum/comments/1yd01ql/latest_image/{,.json,.rss}` | `HTTP 403 Blocked` *(archived post & comment tree read via public Arctic Shift API instead; no Instagram URL present)* |
| `tw-rl.com` WordPress search | `https://tw-rl.com/wp-json/wp/v2/posts?search=aras4rt` (and `giza`, `higgsfield`) | Only **1** `aras4rt` card (`78575`, `Dc5zCC7IoCI`, B&W warrior); `0` *Secrets of Giza* matches |
| TikTok `@aras4rt` | `https://www.tiktok.com/@aras4rt` (via `yt-dlp`) | `account is either private or has embedding disabled` / unable to extract secondary user ID |
| TikTok `@higgsfield.ai` | `https://www.tiktok.com/@higgsfield.ai` (`yt-dlp`, latest 100) | `0` titles matching `aras\|giza\|pyramid\|mask\|myth` |
| Threads `@aras4rt` | `https://www.threads.com/@aras4rt` | `HTTP 200` (`281,387` B) JS shell, `og=[]`, `giza` count `0` |
| Higgsfield AI profile / web search | `https://higgsfield.ai/@aras4rt` & `site:higgsfield.ai "Secrets of Giza"` | `HTTP 404 Not Found`; `0` exact matches |
| Behance / ArtStation | `behance.net/aras4rt`, `artstation.com/aras4rt` | `HTTP 403 Forbidden` |
| YouTube search (`yt-dlp`) | `ytsearch10:aras4rt secrets of giza`, `Secrets of Giza higgsfield`, `aras4rt` | `0` matching *Secrets of Giza* videos |

> [!TIP]
> **How a signed-in human investigator can close Q2 cleanly:** Note that passive `HTTP GET` on an *exact* reel URL (`instagram.com/reel/<SHORTCODE>/`) still exposes `og:title` and `og:description`. If a logged-in user locates the `"Secrets of Giza"` reel directly inside the Instagram app on `@aras4rt`, visually confirm whether the 4-coil spiral mask appears natively alongside the smooth gold masks and record the exact reel shortcode, upload date, and SHA-256 of any reference crop.

---

## Local Raw Artifacts in `ignored/swarm-provenance/` (Not Committed)

Kept strictly outside Git per `.gitignore` and third-party copyright rules:

| Local File (`ignored/swarm-provenance/`) | Bytes | SHA-256 | Role |
| --- | ---: | --- | --- |
| `zdf_XlN1Ms4T6NU_stray_bullet.mp4` | `34,106,364` | `40fb00e4be2dc7f49cac4799885e4207d59baff2c277d53a50012ebf6a77dc94` | Original Zack D. Films 4K AV1 (`2160×3840`, `401+140-19`) |
| `zdf_XlN1Ms4T6NU_h264.mp4` | `2,398,442` | `dc67a076493b3193d004194bc238b7695f69b8dede8040d2b93be90519f218bc` | H.264 `480×854` fast-scrub copy (format `135`) |
| `zdf_XlN1Ms4T6NU_meta.json` | `11,045,380` | `b62f8aea524019fea94745fa401a277662fa17af7114f192296cde43922eaecd` | `yt-dlp --dump-json` metadata for `XlN1Ms4T6NU` |
| `zdf_OtM2LsHaPbY_ricochet_myth.mp4` | `11,163,900` | `555c1eeefc5cbc4288d7159fb2239c035923c3645ff829bccf5f7660d86d8fb6` | Ruled-out Zack D. Films short (*Bullet Ricochet Myth*, 2024) |
| `zdf_2tOYnxhwsDk_pillow_h264.mp4` | `2,785,042` | `2752ec7b9224387aee9bc199cb465c5e7dba371e0d6de79fcd2572784731b228` | Ruled-out Zack D. Films short (*Bullet Under Her Pillow*) |
| `arcana_7713236222688152845_1080p.mp4` | `4,310,042` | `36985743a17f278f7f67a36709daa855afaed58bdfb65869ad320832272df89f` | Unwatermarked `@arcana.aeternum` 1080p HEVC bullet repost |
| `arcana_7713236222688152845.mp4` | `3,683,932` | `866039fcf3c86203ae956c7d7efb093b80ffc69e166caf37809543f91285f38b` | Watermarked `download` (`576×1024`) copy of `7713236222688152845` |
| `arcana_7713236222688152845.info.json` | `18,353` | `0307c9220f0a1813dedf83d43e6713a5afc471b4d5d41ea691177678959a9b41` | `yt-dlp --write-info-json` metadata for `7713236222688152845` |
| `arcana_7711910023038766350_check.mp4` | `5,784,235` | `cdc4a4d5b91753317655744e44b3b64e3164a7002f0529a8eecd14125f039470` | Ruled-out `@arcana.aeternum` Nov 25 elephant-shot clip |
| `aras4rt_Dc5zCC7IoCI_twrl.mp4` | `4,975,217` | `69ccecca7bc3b287ecf8c8d7a0aa4ea3dfb5eb816006c4791358ce8a86b7b572` | Publicly archived `@aras4rt` reel `Dc5zCC7IoCI` (`tw-rl.com`, different video) |
| `aras4rt_Dc5zCC7IoCI_thumb.jpg` | `80,506` | `7ca9bcfbb342735a37d66608fa7e5415b91c455eec978f938b17b61cf9991c41` | Cover thumbnail for `Dc5zCC7IoCI` (`tw-rl.com`) |
| `twrl_78575.html` | `48,998` | `6758c57ed1f3c84df61462c4002130883a1bc580c39a6faa24365a9269477631` | Saved HTML of `https://tw-rl.com/ig-gwpxmwwwc29xogfkztbv/` |
| `reddit_1yd01ql_pyramid_highlight.png` | `1,214,907` | `96ad3813fe7a327b8d849c22a246b923ac34ac21616fa1514766100ce140eb2d` | `NOTICE` Dec 4 Highlight screenshot (`i.redd.it/8r3amoiv2m5i1.png`) |
| `reddit_1yd01ql_qr_highlight.png` | `1,177,087` | `5f9e3ff39410912d1274c079d8deea79168f059ee55ccfe6934a52e9479d4671` | `JOIN` Dec 4 Highlight QR screenshot (`i.redd.it/xt0ixektem5i1.png`) |
