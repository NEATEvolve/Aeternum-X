# Clues & Transmissions

This file catalogs all documented content mechanics, hidden layers, encoded transmissions, captions, Telegram notices, and asset provenance across the Arcana Aeternum network as of **December 6, 2026 (`20:43 UTC`)**.

## 1. Invitation Card & Format

**Status:** `VERIFIED` *(all **`110 / 110`** live videos audited across the three TikTok gates on `2026-12-06T20:21–20:43 UTC`; see [three-gate drop](../Evidence/2026-12-06_gates-and-transmissions/README.md) and [card variants](../Evidence/2026-12-06_gates-and-transmissions/three_gates_envelope_cards.png))*

Almost every video follows a bait-and-switch short-form template optimized for TikTok watch time:

1. Opens with a reposted viral clip or 3D animated short (riddles, survival stories, odd facts). Multiple clips across all three gates retain visible **`ZACK D. FILMS`** watermarks (e.g., `@initium #04, #05, #09, #34`; `@codex #03, #14, #18, #23`; plus `@arcana` uploads) and typically cut off before their resolution. Five source clips are reused across gates (e.g., *"the special clay"* on all three gates; *"half the universe dies"* uploaded **`91 s` apart** on `@codex #09` and `@arcana #12`); `@codex #19` and `#20` are an exact duplicate chess-table re-upload (`3,091,430` B, `41`-byte MP4 metadata diff).
2. Transitions to a wax-sealed envelope (eye-in-a-triangle seal) colored by account (**Black** = `@arcana.aeternum`, `46` videos; **Red** = `@initium.aeternum`, `36` videos; **Gold** = `@codex.aeternum`, `28` videos). All three gates share one bare paper-slide envelope SFX template (`xcorr = 0.698–0.818`). Nearly all uploads place the envelope at the end; `@arcana #08` (Dec 5 `Cruise-Ship`, `44.13 s` downloaded) places it **mid-video** (`20.7–29.5 s`), and `@arcana #07` (`20.30 s`, `331,400` views) uses a short outro (`12–20 s`). `@initium.aeternum` shifted its splice `~1.13 s` earlier after `#26` (`30.93 s` on `#36–#26` -> `29.80 s` on `#25–#01`).
3. Opens to display:

```text
THIS IS YOUR OFFICIAL INVITATION
JANUARY 1ST, 6PM GMT
FEW ARE CALLED TO SEEK.
FEWER STILL SHALL ENTER.
```

Notes:
- **Scriptural echo:** Paraphrases Matthew 22:14 (*"many are called, but few are chosen"*) and Luke 13:24 (the narrow door). Compare with `xiii.sol`'s direct citation of `M:22:14` in [Hypotheses & Precedent](Hypotheses-And-Precedent.md).
- **Verified `8pm -> 6PM GMT` countdown shift (`11`-stage `@arcana.aeternum` evolution):** Stages 0–2 (`#46–#28`, `2026-11-22T18:44:50Z` – `2026-11-28T14:56:42Z`, `19` videos) used gold cursive **`8pm GMT`** — with Stage 0 (`#46–#30`, `17` videos) running a slow `~12 s` envelope fade from `~5 s`. Beginning at **`#27`** (`7713320152548298015`, `2026-11-28T20:21:49Z`, caption `ACCEPT // OR REGRET CLOCK STATUS: UPDATED`), `@arcana.aeternum` switched to typewriter **`6PM GMT`**, maintained across `#27–#01` (`27` videos) and on **100%** of `@initium.aeternum` (`36 / 36`) and `@codex.aeternum` (`28 / 28`) uploads. Full 11-stage table is recorded in [2026-12-06_gates-and-transmissions/README.md](../Evidence/2026-12-06_gates-and-transmissions/README.md).
- **`@arcana.aeternum` live bio (`2026-12-06T20:22:21Z`, verbatim):** `"New Order: 1 January / No Crypto. No Course. This is not a GAME. / Those who remain will do so by choice. Those who enter will do so with intent. / The ORDER begins."` *(Unverified operator claim, not proof; both companion gate bios are empty.)*

---

## 2. Hidden Layer 1 — The Gold-Masked Figure

**Status:** `VERIFIED` *(confirmed across **`29 / 29`** `@arcana.aeternum` clips `#29–#01`; **`0 / 17`** on Stage 0 `#46–#30`; **`0 / 36`** on `@initium.aeternum`; **`0 / 28`** on `@codex.aeternum`)*

Present **exclusively** on `@arcana.aeternum` (black envelope). High-pass averaging (`n = 68` frames) confirms early Stage-0 uploads (`#46–#30`, `Nov 22–27 14:11Z`) contain **no** gold-masked figure. The overlay **debuts on `#29`** (`7712937828769893663`, `2026-11-27T19:38:11Z`) and appears on every subsequent upload (`#29–#01`). It is **not** custom 3D placement per clip—it is a **single static portrait image** (a figure seated in a leather armchair wearing a dark suit, black gloves resting on the armrests, white shirt, crimson red tie, white cuffs, and metallic gold full-face mask with a vertical forehead seam, candelabra on the left) pinned at fixed top-center coordinates during **`~3–9 s`** using low-opacity `Screen`/additive blending:

- **Cross-gate subtraction proof (`VERIFIED`):** Frame-synced pairwise subtraction on shared source clips isolates the portrait exclusively on `@arcana.aeternum`:
  - `arc#28 − ini#32`: `top_ROI mean = 8.01` vs. `ini#32 − arc#28 = 0.86` (36-frame average `5.0–8.5 s`, [isolated_gold_mask_arc28_minus_ini32.png](../Evidence/2026-12-06_gates-and-transmissions/isolated_gold_mask_arc28_minus_ini32.png); left white cuff edge is visible in the crop while right cuff, hands, and black gloves lie at/below the lower crop border — full gloved hands on armrests are visible in uncropped `Cruise-Ship.m4v` at `05.0 s`).
  - `arc#27 − ini#36`: `6.46` vs. `1.49`; `arc#12 − cod#09` (`t = 7.00 s`): `11.41` vs. `1.42`.
- **Direct 4K source subtraction proof on bullet clip (`VERIFIED`):** Subtracting Zack D. Films' original 4K Short `XlN1Ms4T6NU` from `@arcana #28` (`4× max(arcana − zdf, 0)`, [bullet_overlay_residual_control.png](../Evidence/2026-12-06_asset-provenance/bullet_overlay_residual_control.png)) cleanly isolates the portrait across `t = 3–9 s` (water tower at `f#120`, target baffle with crimson tie over the charcoal silhouette's head box at `f#210` [`MAE = 18.90, mean = +18.32, r = 0.91498`], and safety barrier at `f#270` [`MAE = 12.60, mean = +12.34, r = 0.88381`, rendered larger/brighter]).

| Clip | Placement / Status |
| --- | --- |
| Food smuggling | Seated at the table behind the family *(community description of the same fixed overlay; `#29–#01` all `VERIFIED`)* |
| `#29` Debut (`7712937828769893663`, `Nov 27 19:38Z`) — **`VERIFIED`** | Exact first appearance of the gold-masked figure overlay (`8pm GMT` cursive card, no Base64) |
| `#28` Bullet ricochet (`7713236222688152845`, `Nov 28 14:56Z`) — **`VERIFIED`** | Fixed center-top (`3–9 s`), isolated against both `XlN1Ms4T6NU` (`f#120` water tower, `f#210` target baffle, `f#270` barrier) and `@initium #32` |
| `#27` Tsunami baby (`7713320152548298015`, `Nov 28 20:21Z`) — **`VERIFIED`** | Fixed center-top (`arc#27 − ini#36` `top_ROI = 6.46` vs. `1.49`); community described as standing behind people in the waves |
| `#25` Revolving door (`Transmission-7A-14.m4v`, `29.98 s`, `vid:...dc65jk`) — **`VERIFIED`** | Fixed center-top (`~5–9 s`); left-shoulder reflection dots spill over the opaque metal door frame at `07.0 s` |
| `#10` Ostrich-egg drilling (`Transmission-7A-17.m4v`, `36.57 s`, `vid:...dc9gs6`) — **`VERIFIED`** | Fixed center-top (`~5–9 s`), behind auto-cutout foreground subject |
| `#08` Cruise ship (`Cruise-Ship.m4v`, Dec 5, `44.13 s`, `vid:...dca16s`) — **`VERIFIED`** | Fixed center-top (`~5–9 s`), leather armchair & gloved hands clearly visible at `05.0 s` |
| `#05` Hospital morgue / "body-bag" (`Download.m4v`, `29.53 s`, `vid:...dca742`) — **`VERIFIED`** | Fixed center-top (`~3–9 s`), clearly visible at `07.0 s` (light-switch wall) and `09.0 s` (`ZACK D. HOSPITAL` facade); faint forehead ghosting at `03–06 s` |
| `#06` Dog / wheelchair (`Dog2.m4v`, `29.53 s`, `vid:v12044gd...dca4m2`) — **`VERIFIED`** | Fixed center-top (`~3–9 s`, faint forehead glint) |
| `#03` Puppy / prosthetics (`Dog1.m4v`, `29.53 s`, `vid:...dcak3c`) — **`VERIFIED`** | Fixed center-top (`~3–9 s`, visible at `06.0 s`, `09.0 s`) |
| `#02` Tractor / rope (`Newest.m4v`, Dec 6, `29.53 s`, `vid:...dcap5o`) — **`VERIFIED`** | Fixed center-top (`~3–9 s`; at `07–09 s`, forehead glint, tie, and sparkles blend directly across the character's dark shirt & arm) |
| `#01` Glowing hand (`7716288732235681038`, `Dec 6 20:21Z`) — **`VERIFIED`** | Latest (46th) `@arcana.aeternum` upload; same fixed `3–9 s` overlay |

Companion gates **`@initium.aeternum` (`0 / 36`)** and **`@codex.aeternum` (`0 / 28`)** are confirmed blank via multi-video high-pass averaging (`t = 1..15 s`).

---

## 3. Hidden Layer 2 — Base64 Transmissions

**Status:** **`VERIFIED` across all `110 / 110` live videos** — exactly **`4 × [TRANSMISSION // 7A-14]`** (`#28–#25`) and **`15 × [TRANSMISSION // 7A-17]`** (`#24–#10`) on `@arcana.aeternum`; **`0`** Base64 overlays on the remaining `27` `@arcana.aeternum` videos (`#01–#09`, `#29–#46`; `clean_mx = 1.0–1.9/255`), `36 / 36` `@initium.aeternum`, and `28 / 28` `@codex.aeternum` ([all-19 strip](../Evidence/2026-12-06_gates-and-transmissions/arcana_all_19_transmissions_strip.png), [`7A-14` crop](../Evidence/2026-12-06_transmission-7a-14/t14_b64_averaged_25_29s.png), [`7A-17` crop](../Evidence/2026-12-06_three-video-comparison/t17_b64_averaged_27_29s.png)). Upper-band checks (`y = 0%–25%`) found `0` hidden overlays.

Faint text overlays placed beneath the opening envelope on `@arcana.aeternum` (black envelope) uploads. Reproduce all decodes and the OCR audit locally with:

```powershell
python tools\decode_transmissions.py
```

### `[TRANSMISSION // 7A-14]` (Exactly `4 ×`: `#28–#25`, `Nov 28 14:56Z – Nov 29 17:07Z` — `VERIFIED`)

Debuts on **`#28`** (`7713236222688152845`, `2026-11-28T14:56:42Z`, bullet clip, still gold cursive `8pm GMT`) and repeats across `#27–#25` (`6PM GMT` typewriter), with `clean_mx = 44.2–46.5/255` and normalized cross-correlation **`NCC = 0.99353 – 0.99997`** vs. `#25` (`Transmission-7A-14.m4v`, `vid:...dc65jk`, `256,800` views, verified pixel-for-pixel via 122-frame average `25.5–29.5 s`). Enters with a red/white vertical chromatic-glitch fade (`22.0 s`), rendered **center-aligned** at low opacity (max raw luma `45.9 / 255`, ~`18%`) with plaintext footer `// END OF TRANSMISSION`:

```text
[TRANSMISSION // 7A-14]
UHJvdG9jb2w6IExVQ0lGRVIgaGFzIGJlZW4gaW52b2tlZC4=
// END OF TRANSMISSION
```

- **Decoded UTF-8 plaintext:**
  ```text
  Protocol: LUCIFER has been invoked.
  ```

- **Font root cause:** Uses a bold geometric sans-serif font in which uppercase `I` and lowercase `l` render as visually indistinguishable straight vertical bars—directly causing the early Reddit OCR errors below.

#### OCR Discrepancy Audit (Early Reddit Transcript)

Early Reddit posts copied the overlay using OCR (which also turned *"invitation"* into `"invitatin"`, *"6pm GMT"* into `"Spm GIMT"`, *"seek"* into `"seeke"`, and `//END` into `"I/END"`). The resulting **47-character** string fails direct Base64 decoding:

```text
Raw OCR (47 chars):   UHJvdG9jb2w6lExVQ0|GRVlgaGFz|GJZW4gaW52b2tIZC4=
Corrected (48 chars): UHJvdG9jb2w6IExVQ0lGRVIgaGFzIGJlZW4gaW52b2tlZC4=
```

Aligning all 12 four-character Base64 quartets shows every discrepancy falls inside **5 quartets**—five classic vertical-stroke glyph substitutions (`I` / `l` / `|`) plus one dropped `l` in Quartet 8:

| Quartet | Raw OCR | Corrected | Decoded Bytes | Distortion |
| --- | --- | --- | --- | --- |
| Q1 | `UHJv` | `UHJv` | `Pro` | — |
| Q2 | `dG9j` | `dG9j` | `toc` | — |
| Q3 | `b2w6` | `b2w6` | `ol:` | — |
| Q4 | `lExV` | `IExV` | ` LU` | `l` -> `I` |
| Q5 | `Q0|G` | `Q0lG` | `CIF` | `|` -> `l` |
| Q6 | `RVlg` | `RVIg` | `ER ` | `l` -> `I` |
| Q7 | `aGFz` | `aGFz` | `has` | — |
| Q8 | `|GJ` *(3 chars)* | `IGJl` | ` be` | `|` -> `I`, omitted `l` |
| Q9 | `ZW4g` | `ZW4g` | `en ` | — |
| Q10 | `aW52` | `aW52` | `inv` | — |
| Q11 | `b2tI` | `b2tl` | `oke` | `I` -> `l` |
| Q12 | `ZC4=` | `ZC4=` | `d.` | — |

The public community Google Doc (exported `2026-12-06`) independently records the exact clean 48-character string.

### `[TRANSMISSION // 7A-15]` and `[TRANSMISSION // 7A-16]`

**Status:** **`VERIFIED` absent in current corpus (`0` hits) / cause `UNVERIFIED`.**
- Watermark-masked pixel scan (`y = 79%–98%` and `y = 0%–25%`) across all **`110 / 110`** live videos, **`110`** captions, **`3`** bios, **`2,134`** scanned public TikTok comments (`1,090` `@arcana` + `648` `@initium` + `396` `@codex`), all `7` archived `r/ArcanaAeternum` posts / `13` comments, `r/ARG` `1yd1od6`, Google Doc tracker (mentioned solely as missing), Wayback CDX (`0` captures), and web indexes returned **`0` hits**.
- **`26.05 h` inter-post gap:** `@arcana.aeternum` jumps directly from `#25` (`2026-11-29T17:07:25Z`, last `7A-14`) to `#24` (`2026-11-30T19:10:34Z`, first `7A-17`) — its **longest inter-post gap** across the 15-day catalog (routine overnight gaps reach `20.83–23.24 h`). Whether `7A-15` and `7A-16` were skipped intentionally, left as unpublished drafts, or deleted on Nov 30 cannot be determined from public data (`UNVERIFIED`).

### `[TRANSMISSION // 7A-17]` (Exactly `15 ×`: `#24–#10`, `Nov 30 19:10Z – Dec 4 19:27Z` — `VERIFIED`)

Debuts on **`#24`** (`7714043954500554014`, `2026-11-30T19:10:34Z` — **1 day earlier** than prior `"Dec 1"` estimate) and repeats across `#24–#10` (`clean_mx = 46.9–49.8/255`, **`NCC = 0.99356 – 1.00000`** vs. `#10` `Transmission-7A-17.m4v`, `vid:...dc9gs6`; enters with a red/white vertical chromatic-glitch fade at `22–23 s`, verified pixel-for-pixel via 62-frame average `27–29 s`). **Dropped at `#09`** (`7715585825198640414`, `2026-12-04T22:53:49Z`, `clean_mx = 1.5/255`), which retains only the `https://t.me/aeternumsecret` QR outro card. *(Commenter mis-transcription on `#15` `7715177887804050719` writing `"The truth beyond the veil is only the beginning"` is disproved by the pixel strip: `#15` carries standard `7A-17`, `NCC = 0.99393`.)*

| Line | Base64 | Length | Decoded UTF-8 Plaintext |
| --- | --- | --- | --- |
| 1 | `UGF5bG9hZC0xOiBRdWVzdGlvbiBldmVyeXRoaW5nLg==` | 44 | `Payload-1: Question everything.` |
| 2 | `UGF5bG9hZC0yOiBUaGUgdHJ1dGggYmVnaW5zIHdoZXJlIHJlYWxpdHkgZW5kcy4=` | 64 | `Payload-2: The truth begins where reality ends.` |
| 3 | `U3RhdHVzOiBUUkFOU01JU1NJT04gQ09NUExFVEU=` | 40 | `Status: TRANSMISSION COMPLETE` |

### Header Tag Check (`7A-14` .. `7A-17`)

Interpreting the tag bytes as raw hexadecimal does not yield printable ASCII pairs:
- `0x7A` = `122` (`'z'`)
- `0x14` = `20` (ASCII `DC4`, non-printable control character)
- `0x15` = `21` (`NAK`), `0x16` = `22` (`SYN`), `0x17` = `23` (`ETB`)

Most likely, `7A-##` is a sequential log/episode ID prefix rather than hex-encoded text. Also note that `14`..`17` sequentially incrementing leaves a two-slot gap (`15`, `16`)—either unpublished, deleted, posted elsewhere, or intentionally skipped to provoke searching.

---

## 4. Bullet Ricochet Clip Details — Resolved FALSE LEAD

**Status:** **`VERIFIED` — FALSE LEAD** *(native third-party 3D animation textures; zero edited clue text or eye graphic; see [asset-provenance drop](../Evidence/2026-12-06_asset-provenance/README.md))*

Frame-aligned pixel comparison (`0`-frame lag, full-frame Pearson `r = 0.983–0.997` across `t = 3–9 s`) between **uninvolved creator Zack D. Films'** original 4K YouTube Short **`XlN1Ms4T6NU`** (*"The Stray Bullet That Changed Direction 😰"*, `2026-11-27T20:30:27Z`, `2160×3840`) and `@arcana.aeternum`'s repost **`#28`** (`7713236222688152845`, `2026-11-28T14:56:42Z` — **`+18 h 26 m 15 s`** later, `1080×1920`) disproves both reported clues:

- **Overhead range-board strings (`VERIFIED` native texture — [diff crop](../Evidence/2026-12-06_asset-provenance/bullet_board_stencil_diff_f0180.png)):** Present verbatim in 4K `XlN1Ms4T6NU` as a tiled **4-line hyphenated white stencil** on every wooden overhead safety baffle (`f#180` stencil ROI **`r = 0.98025`**, `MAE = 12.93 / 255`, **zero added digits**). Correction to the Dec 4 tracker: Line 1 is **duplicated twice** and uses hyphens (`-`), not middots (`·`):
  ```text
  8432 - P10325023 - 01
  8432 - P10325023 - 01
  2B - 10325011
  10325023 - 01
  ```
- **Shooting-target chest graphic (`VERIFIED` native anatomical scoring graphic, NOT an eye — [diff crop](../Evidence/2026-12-06_asset-provenance/bullet_target_chest_diff_f0180_f0210.png)):** Native 4K inspection shows a **standard tactical anatomical vital-zone silhouette** holding a detonator: trapezoidal cranial/ocular box labeled **`10`**, equilateral **thoracic triangle labeled `8`** at all three interior corners over stylized lungs/trachea, circular **`10`-point heart/aorta ring** in the center, rectangular **`6` abdominal box** over intestines, and **five waist pouches labeled `C-4`**. Frame-aligned diffs: `f#180` olive target **`r = 0.95149`** (`MAE = 12.06/255`), `f#210` charcoal target **`r = 0.94834`** (`MAE = 10.85/255`). Low-resolution mobile compression and background blur caused the `8`-triangle + `10`-circle to resemble an eye-in-a-triangle.
- **Ruled-out clips checked:** Zack D. Films `OtM2LsHaPbY` (*Bullet Ricochet Myth*, 2024), `2tOYnxhwsDk` (*Bullet Under Her Pillow*), and `@arcana.aeternum #36` (`7711910023038766350`, Nov 25 elephant survival clip). The *only* genuine additive edit in `#28` (`t = 3–9 s`) is `@arcana.aeternum`'s static gold-masked figure overlay (§2).

---

## 5. Audio / Spectrogram Lead (`"HEAR THE WIND."` & Full Spectrogram v2 Recovery)

**Status:** **`VERIFIED`** *(all **`110 / 110`** live videos audited for audio era; **all 5 rows of Spectrogram v2 recovered verbatim** via TikTok's `128 kb/s MP3` `music.playUrl`. See [high-bitrate 128k drop](../Evidence/2026-12-06_spectrogram-v2-highrate/README.md), [three-gate comparison](../Evidence/2026-12-06_gates-and-transmissions/three_gates_spectrogram_comparison.png), [Spec v2 32k drop](../Evidence/2026-12-06_spectrogram-v2-hidden-text/README.md), [Spec v1 drop](../Evidence/2026-12-06_hear-the-wind-spectrogram/README.md), [3-video matrix](../Evidence/2026-12-06_three-video-comparison/README.md), and [`7A-14` drop](../Evidence/2026-12-06_transmission-7a-14/README.md).)*

### Complete Three-Era Audio Boundaries (`@arcana.aeternum` `46 / 46`; Companions `0 / 64`)

1. **Era 1 — Bare template SFX (`#46–#07`, `40` clips, `2026-11-22T18:44:50Z` – `2026-12-05T15:27:55Z`):** Includes all `7A-14` (`#28–#25`), `7A-17` (`#24–#10`), QR-only `#09`, `Cruise-Ship` (`#08`, `Dec 5 13:42:14Z`), and short ice block `#07` (`7715842019314126110`, `Dec 5 15:27:55Z`, `20.30 s`, `331,400` views, `qw_rms = -63.59 dB`). No spectrogram (`-98.7 dB` quiet wing in `32k` baseline). Companion gates share the exact same bare paper-slide template with **`0`** spectrograms (`@initium` `36/36`, `#01` vs. `@arcana #10` `r = 0.69792`; `@codex` `28/28`, `#01` vs. `@arcana #10` `r = 0.80447`, vs. `@initium #01` `r = 0.81771`).
2. **Era 2 — Spectrogram v1 (`#06–#04`, `3` clips, `2026-12-05T17:46:55Z` – `2026-12-06T01:08:43Z`):** Wide Eye-of-Providence bricked pyramid only (apex `~11.8–12.0 kHz`, **`0` hidden text** up to `15.5 kHz`, `-67.1 dB` quiet wing). Debuts on `#06` (`Dog2.m4v`, `7715877794655374606`, `v12044gd...dca4m2`), continues on `#05` (`Download.m4v`, `7715917962963586334`, `...dca742`, `"HEAR THE WIND."`), and closes on **`#04`** (`7715991672982670623`, `Dec 6 01:08:43Z`, verified Era 2 in `128 kb/s MP3`).
3. **Era 3 — Spectrogram v2 (`#03–#01`, `3` clips, `2026-12-06T11:14:57Z` – `2026-12-06T20:21:27Z`):** Unobstructed left pyramid (`20.4–23.8 s`) + **5-row hidden English quote** (`24.16–28.76 s`, `-70.05 dB` quiet wing). Reproduced across all three Dec 6 Era-3 uploads via `128 kb/s MP3`: **`#03`** (`Dog1`, `7716147652441804063`, `11:14:57Z`), **`#02`** (`Newest`, `7716235378859969823`, `16:54:23Z`, **`r = 1.000000`** vs. `Dog1`), and **`#01`** (`7716288732235681038`, `20:21:27Z`, 46th video, **`r = 0.997910`** in quiet zone `26.3–28.8 s`, `r = 0.980519` on slide).

### Spectrogram v2 — All 5 Rows Recovered Verbatim (`128 kb/s MP3`, `VERIFIED`)

Phase-cancelling the averaged `Dog1` + `Newest` `128 kb/s MP3` mono downmix against the averaged Era-1 bare-SFX reference (`Transmission-7A-17` + `Cruise-Ship`, lag **`+29,266 samples` / `+0.66363 s`**, fractional delay **`τ = +4.831 μs`**; native MP3 lags `.m4v` by `+8,211 samples` / `+0.18619 s`) isolates all five bold all-caps rows cleanly ([full recovered plot](../Evidence/2026-12-06_spectrogram-v2-highrate/spec_v2_full_text_recovered_128k.png), [row zooms](../Evidence/2026-12-06_spectrogram-v2-highrate/spec_v2_rows_zoom_128k.png), [3-upload comparison](../Evidence/2026-12-06_spectrogram-v2-highrate/spec_v2_three_uploads_128k.png)):

```text
CURIOSITY LED YOU
BENEATH THE SURFACE.
STRANGE HOW IT
VANISHES WHEN THE
SUBJECT IS AUTHORITY.
```

| Row | Active Band (`-10 dB` peak, `128k MP3`) | Video-Sync Span (`s`) | Chars | Status |
| --- | --- | --- | ---: | --- |
| **Row 5** *(top)* | `10,379.0 – 11,412.6 Hz` | `~24.16 – 27.941` | `17` | `VERIFIED` (`128k MP3` ×3 uploads) |
| **Row 4** | `8,354.9 – 9,345.4 Hz` | `~24.16 – 28.538` *(incl. `.`)* | `20` | `VERIFIED` (`128k MP3` + `96k`/`64k HE-AAC v1`) |
| **Row 3** | `6,201.6 – 7,321.3 Hz` | `~24.16 – 27.281` | `14` | `VERIFIED` (`128k MP3` + `96k`/`64k HE-AAC`) |
| **Row 2** | `4,177.4 – 5,297.2 Hz` | `~24.16 – 27.943` | `17` | `VERIFIED` (all 5 tiers) |
| **Row 1** *(bottom)* | `2,153.3 – 3,186.9 Hz` | `~24.16 – 28.755` *(incl. `.`)* | `21` | `VERIFIED` (all 5 tiers) |
| **Headroom above R5** | `11,413 – 15,500 Hz` | `20.3 – 28.9` | `0` | `VERIFIED` empty (`4.09 kHz`, no Row 6/7) |

- **Mean row spacing:** `2,056.4 Hz` (left-aligned at `~24.16 s`; both 17-char rows end identically at `27.941 s` vs. `27.943 s`). Pre-envelope `0.0–20.3 s` is normal stereo borrowed audio (`L − R` RMS `0.0456` -> `0.00001` post-`20.3 s`).
- **Quote origin (`VERIFIED` negative search):** Exact-phrase web searches returned **`0` exact matches** to any indexed book, poem, film, or aphorism — consistent with **original campaign copy** (Arendt's *What Is Authority?* and Beckett's *Molloy* excluded). Community comparison: `r/ArcanaAeternum` Dec 6 post `1yeds6s` PNG returned `HTTP 404`; post `1yedxam` PNG showed the same `32 kb/s` `6.89 kHz` SBR wall.

### 5-Tier TikTok Audio Codec Staircase (`Newest` `7716235378859969823` — `VERIFIED`)

Local `.m4v` files (`Dog1`, `Newest`, `Transmission-7A-17`) each contain **only `1` audio `trak`** (`HE-AACv2`, `AOT=29`, `eb8a0800`, `0` alternate audio tracks). Probing all distinct TikTok delivery formats ([codec comparison](../Evidence/2026-12-06_spectrogram-v2-highrate/spec_v2_codec_tier_comparison.png)) explains why `download` obscures Rows 3–5 (in `32 kb/s HE-AACv2`, SBR overwrites glyphs above `6.89 kHz` with `+8 QMF` / `+5,512.50 Hz` copies):

| Delivery Tier | Audio Codec & Bitrate | Measured Core Cutoff | `R3 r` | `R4 r` | `R5 r` | Intact Rows |
| --- | --- | --- | ---: | ---: | ---: | --- |
| `download` *(`.m4v`)* | `HE-AACv2`, `32 kb/s` (`32,026 bps`) | **`~6.89 kHz`** (`QMF 10`) | `0.713` | `0.440` | `0.360` | R1–R2 (R3 split) |
| `h264_720p` | `HE-AACv2`, `64 kb/s` (`64,006 bps`) | **`~8.60 kHz`** | `0.974` | `0.650` | `0.545` | R1–R3 (R4 split) |
| `bytevc1_540p` | `HE-AAC v1`, `64 kb/s` (`64,006 bps`) | **`~9.65 kHz`** (`QMF 14`) | `0.965` | `0.986` | `0.774` | R1–R4 |
| `bytevc1_720p` / `1080p` | `HE-AAC v1`, `96 kb/s` (`96,009 bps`) | **`~9.65 kHz`** (`QMF 14`) | `0.986` | `0.993` | `0.772` | R1–R4 |
| `music.playUrl` *(original sound)* | **`MP3`, `128 kb/s`**, `44.1 kHz` | **`~15.5 kHz`** *(no SBR)* | `1.000` | `1.000` | `1.000` | **R1–R5 (ALL)** |

- **Source-upload `TEEditor` metadata (`VERIFIED`):** TikTok's `music.playUrl` MP3 transcoder (`Lavf58.28.101`) preserves source QuickTime container tags across **all `7` audited Era 1–3 MP3s**: `major_brand: qt`, `bitrate: 6912000`, literal JSON `com.apple.quicktime.software` including `"TEEditor":"2"` (`"transType":"0"`, except `"transType":"1"` on `7716288732235681038`), and distinct 32-hex `com.apple.quicktime.copyright` IDs per upload — noted strictly as observed metadata indicating consistent mobile export tooling across all three eras.

### Spectrogram v1 Details (`Dog2.m4v` & `Download.m4v`)

On Dec 5, video captions changed to **`"HEAR THE WIND."`** Independent analysis of a downloaded copy of the `@arcana.aeternum` morgue clip (`29.53 s`, `576×1024`, `30 fps`, SHA-256 `23179469a23dd7a4f4974988e666209db0d3d0f9494873923d001d10ec436ffe`, TikTok internal ID `vid:v15044gf0000dca742fog65mpe2lrt50`, `HE-AACv2` `44.1 kHz` `32 kb/s`) confirms the audio contains an **intentionally synthesized spectrogram image**:

- **Clean mono splice at `20.0 s`:** Stereo difference (`L - R`) RMS is `0.0062–0.0437` during the borrowed Zack D. Films morgue short (`0–20 s`), then drops to **exact `0.0000`** for the entire black-envelope sequence (`20.0–29.35 s`).
- **Embedded artwork (`20.7–28.5 s`, centered `24.6 s`):** A **3-tier bricked pyramid with an Eye of Providence capstone** spanning `~1.6–12.0 kHz`:
  - Horizontal brick seams at **`~1,809 Hz`** (base), **`~2,498 Hz`**, **`~3,596 Hz`**, and **`~4,996 Hz`** (capstone separator bar).
  - Curved lower eyelid arc dipping to **`~5,700 Hz`** inside the capstone (revealed clearly after subtracting vertical broadband noise from the `23.6–26.2 s` paper-slide SFX).
  - Apex peaking at **`~12,000 Hz`**.
- **Important false-lead debunk (`"3 stacked pyramids"`):** The two fainter pyramid replicas above `~7 kHz` are **`HE-AACv2` Spectral Band Replication (SBR) QMF artifacts**, **not** extra pyramids. Right-wing (`26.8–27.8 s`) peak frequencies shift upward by exact integer multiples of the 44.1 kHz 64-band QMF width (`689.0625 Hz`):
  - **Ghost #1:** `+8 QMF bands` = **`+5,512.500 Hz`** (`1,808.8 -> 7,321.3 Hz`, `2,497.9 -> 8,010.4 Hz`, `3,596.0 -> 9,108.5 Hz`, `4,199.0 -> 9,711.5 Hz`, `4,995.7 -> 10,508.2 Hz` — exact `0.00 Hz` error).
  - **Ghost #2:** `+14 QMF bands` = **`+9,646.875 Hz`** (`2,497.9 -> 12,144.7 Hz`, `3,596.0 -> 13,242.9 Hz` — exact `0.00 Hz` error, truncated at the `~16.2 kHz` SBR low-pass cutoff).
- **Clean differential SFX subtraction (`0.998852` template proof):** Across `21.0–29.2 s`, `Cruise-Ship.m4v` and `Transmission-7A-17.m4v` share an identical bare black-envelope SFX track (`0.998852` zero-lag correlation, **no** spectrogram). Phase-aligning `Transmission-7A-17.m4v` to `Download.m4v` (`lag = +0.66361 s`, `corr = 0.784414`, `alpha = 0.9412` over `20.0–28.9 s`) and subtracting spectral power (`Download dB − Clean dB`) **completely removes the `23.6–26.2 s` paper-slide SFX and single-frame clicks**, exposing a vertical oval iris/pupil inside the eye and confirming **no hidden text behind the paper slide**.
- **Negative findings across audited clips:**
  - **No hidden ASCII text, digits, URLs, or Morse tones** detected in the spectrogram (raw, row-normalized, or 2D high-pass).
  - **No reversed speech** (verified by listening to both forward and reversed `20.0–29.35 s` WAV slices).
  - **No Base64 `TRANSMISSION // 7A-##` overlay** below the black envelope (`106` averaged frames across `y = 805–1020`, max mean luma `1.65 / 255`).
  - **No hidden MP4 container data** (`ftyp`/`moov`/`free`/`mdat`, `0` trailing bytes, only standard TikTok tags inside `moov`).

Reproduce locally:

```powershell
python tools\extract_spectrogram.py ignored\Download.m4v --out-dir Evidence\2026-12-06_hear-the-wind-spectrogram
```

---

## 6. Notable Verified Captions

**Status:** `VERIFIED` *(all `110 / 110` live captions cataloged in [gates_video_inventory_2026-12-06.json](../Evidence/2026-12-06_gates-and-transmissions/gates_video_inventory_2026-12-06.json))*

`@arcana.aeternum` uses **`35` unique caption variants** across `46` uploads, whereas **`@initium.aeternum`** repeats `"Accept or Regret."` identically on `36 / 36` uploads and **`@codex.aeternum`** uses only two base phrases (`"Accept or regret."` ×16, `"Now or never."` ×12 — `4` variants incl. trailing spaces). Key chronological `@arcana.aeternum` milestones:

| Index | Upload (UTC) | Verbatim Caption | Milestone |
| --- | --- | --- | --- |
| `#46` | `2026-11-22T18:44:50Z` | `Follow to Accept the Invitation.` | First upload on `@arcana.aeternum` |
| `#45` | `2026-11-22T20:50:36Z` | `New order commences on 1st of jan. Follow to Accept the invitation.` | Earliest explicit Jan 1 reference |
| `#33` | `2026-11-26T11:40:17Z` | `Accept or regret. Follow to accept the invitation, hesitate and get replaced.` | Urgency / scarcity phrasing |
| `#28` | `2026-11-28T14:56:42Z` | `Codename Invoked. Accept or Regret.` | First `7A-14` (`LUCIFER`), cursive `8pm GMT` |
| `#27` | `2026-11-28T20:21:49Z` | `ACCEPT // OR REGRET CLOCK STATUS: UPDATED` | First typewriter `6PM GMT` switch |
| `#24` | `2026-11-30T19:10:34Z` | `The World Shall See. Follow to accept the invitation.` | First `7A-17` (after `26.05 h` gap) |
| `#21` | `2026-12-01T19:28:22Z` | `Its now or never.` | Early tracker quote confirmed |
| `#15` | `2026-12-03T20:30:46Z` | `Accept and know the truth.` | Early tracker quote confirmed |
| `#14` | `2026-12-04T08:54:06Z` | `Accept or Regret. Join the channel in highlight for updates.` | First Highlight Telegram mention (`+2 h 11 m` after TG Post 1) |
| `#13` | `2026-12-04T13:25:58Z` | `Accept or Regret. Checkout the “join” highlight for updates.` | Names `"join"` Highlight |
| `#12` | `2026-12-04T14:29:56Z` | `Accept or Regret. Join for updates.` | First in-video gold QR outro card |
| `#08` | `2026-12-05T13:42:14Z` | `We Hear You. Follow to accept the invitation check highlight to join.` | `Cruise-Ship` mid-video envelope |
| `#06` | `2026-12-05T17:46:55Z` | `What you see is only the layer. The voice conceals the truth beneath it.` | **Spectrogram v1 debut** (`Dog2`) |
| `#05` | `2026-12-05T20:22:42Z` | `HEAR THE WIND. Follow to accept checkout highlight to stay updated.` | Spectrogram v1 (`Download` morgue) |
| `#03` | `2026-12-06T11:14:57Z` | `Seek the sound. Check the highlight to stay updated.` | **Spectrogram v2 debut** (`Dog1`) |
| `#02` | `2026-12-06T16:54:23Z` | `Accept or Regret the council is formed. Checkout the highlight and join to stay updated.` | Spectrogram v2 (`Newest` tractor) |
| `#01` | `2026-12-06T20:21:27Z` | `Accept or Regret the choice is yours.` | 46th video, Spectrogram v2 |

---

## 7. Reported Direct Message Reply

**Status:** `VERIFIED` *(source comment exists, text-only)* / **`UNVERIFIED`** *(alleged DM itself)*

The primary source was located via the public Arctic Shift archive ([osint-and-radar drop](../Evidence/2026-12-06_osint-and-radar/README.md)): comment **`t1_19ton7bzvrurl`** posted **`2026-12-05T22:12:38Z`** in `r/ArcanaAeternum` thread `1yd1fa5` (`edited: false`, `has_media_metadata: false`, anonymized contributor `contrib_2`):

> “For what you see is the veil.  
> What lies beneath is the trail.  
> The obvious is the noise.  
> What remains hidden is the choice.”

- **Why the DM remains `UNVERIFIED`:** The comment is **text-only** — zero screenshot, screen recording, image URL, TikTok sender handle, or message timestamp — even though the exact same contributor (`contrib_2`) **successfully attached an inline image** (`i.redd.it/qmn5qldmet5i1.jpeg`) in comment `19ton4z1j3ds2` **`88 seconds` earlier** (`2026-12-05T22:11:10Z`) inside the same thread. No independent second screenshot has been located.

---

## 8. Telegram Channel (`t.me/aeternumsecret`)

**Status:** `VERIFIED` *(baseline screenshots `16:54–17:01 UTC`, live delta & monotonic `?embed=1` audit `20:22–20:24 UTC`, all `4` in-video QR outro cards, and archived Dec 4 `JOIN` Highlight QR verified `2026-12-06`; see [Telegram captures](../Evidence/2026-12-06_telegram-aeternumsecret/README.md), [OSINT delta](../Evidence/2026-12-06_osint-and-radar/README.md), and [gold QR frame](../Evidence/2026-12-06_three-video-comparison/t17_qr_card_35s.png).)*

All **`4` standalone gold QR outro cards** (`@arcana.aeternum #12–#09`, `30.0–36.5 s`, silent tail; `273,936` zero samples in `Transmission-7A-17.m4v`) **and** the Dec 4 `JOIN` Highlight gold-on-black QR (`i.redd.it/xt0ixektem5i1.png`, inverted) decode via OpenCV (`cv2.QRCodeDetector`) cleanly to **`https://t.me/aeternumsecret`** (no UTM tracking, shortener, or ManyChat ref parameter). Display name: **Aeternum Secret** (numeric channel ID **`5756838303`**).

- **Subscriber growth (`VERIFIED`):** `156` (Dec 4 afternoon, `COMMUNITY-REPORTED`) -> **`2,087`** (`2026-12-06 17:01 UTC`) -> **`2,344`** (`2026-12-06 20:22:06 UTC`, **`+257` / `+12.3%`** over `3h 21m`, ~**`+76.7 subs/hr`**, **`15.03×`** vs. Dec 4).
- **Configuration & web preview:** One-way public broadcast channel (no linked discussion chat, comments, or listed admin DM handle). Passive GET to `t.me/s/aeternumsecret` returns **`HTTP 302 -> t.me/aeternumsecret`**, and `?embed=1` hides body text (`"Please open Telegram to view this post"`, consistent with channel content protection / web-preview restriction) while still exposing exact UTC `datetime`, `views`, and reaction counts.
- **Description (verbatim, unchanged at `20:22:06Z`):** Matches the first two paragraphs of Post 1 word-for-word (*"This channel serves as the official source for announcements, Society updates, and information regarding upcoming events. All official notices, invitations, event schedules, and important communications will be published here first."*).
- **Monotonic message-ID continuity (`id=1..45` scanned `2026-12-06T20:24:20Z`):** Because Telegram assigns channel IDs sequentially without reuse, **`id=9, 10, 11` being strictly consecutive proves zero deleted posts or removed service events occurred between Post 1, Post 2, and Post 3**. **`id=1`** is the `Channel created` service event (`2026-12-04T06:10:29Z`, `33m 10s` before Post 1); **`id=2..8` are absent (`7` setup-window gaps)** — whether deleted drafts or routine avatar/title/pin service events cannot be determined from public embeds. **`id=12..45` are all absent (`Post not found`)** — **no Post 4+** exists as of `20:24:20Z`.

| Msg ID / Role | Exact Posted (UTC) | Views (`16:54Z`) | Views (`20:24Z`) | ⭐ Stars (`+Δ`) | Summary |
| --- | --- | ---: | ---: | --- | --- |
| `id=1` *(Created)* | `2026-12-04T06:10:29Z` | — | — | — | `Channel created` service event |
| `id=2..8` *(Absent)* | *(between `06:10:29Z` & `06:43:39Z`)* | — | — | — | `7` missing IDs during initial setup window |
| `id=9` (**Post 1**) | `2026-12-04T06:43:39Z` | `2,528` | `2.81K` | `52` (`+0`) | Declares channel the sole official source for announcements, Society updates, schedules, and invitations. Anything not issued or acknowledged there is unofficial. |
| `id=10` (**Post 2**) | `2026-12-04T09:50:26Z` | `2,510` | `2.79K` | `36` (`+0`) | **Official TikTok Pages:** Confirms **only three** Invitation Gates (`arcana.aeternum`, `codex.aeternum`, `initium.aeternum`), mutually following each other. *"No fourth official page exists."* |
| `id=11` (**Post 3**) | `2026-12-06T16:15:49Z` | `403` | **`928`** *(`+525`, `2.30×`)* | `11` (`+0`) | **`OFFICIAL NOTICE`:** States *"There will be **no Initiation on 10 December.**"* Labels any page claiming that date *"fraudulent."* Announces an **official Representative of the Society will appear between 15 and 20 December.** |

*(Note: Paid Telegram ⭐ Star reactions total **`99`** across Posts 1–3, unchanged since `16:54–17:01Z`, plus channel Star Gifts `1 gift 💝` enabled.)*

### Disavowed `"10 December"` Copycat Status

Passive probes of **`51` TikTok** and **`119` Telegram** candidate handles returned **`0` campaign or Dec 10 matches** (`VERIFIED` negative; see [Infrastructure Radar](Infrastructure-Radar.md)). However, anonymized public TikTok comments on `@initium.aeternum` and `@codex.aeternum` (`COMMUNITY-REPORTED`) describe a separate page featuring a **`"knockoff white"` envelope** and **`"December 10th"`** date (no time) linking via QR to a **~`400`-member Telegram group**; its exact `@handle` remains unindexed off-platform.

### Linguistic & Timing Observations (Preliminary)

- **Day-month dating + `GMT`:** Post 3 writes **`10 December`** and **`between 15 and 20 December`** (DMY style typical of UK/European/international English), consistent with the invitations' `GMT` time zone.
- **Posting hours:** Telegram Posts 1–3 (`06:43Z`, `09:50Z`, `16:15Z`) and all `110` TikTok uploads cluster heavily in **`08:00–21:59 UTC`** (only `5 / 110` TikTok uploads fell between `00:00` and `06:59 UTC`).
- **Typography:** Curly apostrophes (`Society’s`) and crisp, formal cadence across Posts 2 and 3.

A companion archived TikTok Highlight (**`NOTICE`**, `i.redd.it/8r3amoiv2m5i1.png`, `VERIFIED` screenshot) echoes that only three official Invitation Envelopes exist (**Gold**, **Red**, and **Black**).

---

## 9. Recycled Visuals & Image Provenance (`aras4rt` Spiral Mask)

**Status:** `VERIFIED` *(3D spiral-mask consistency across Dec 4 Highlights & separate `@aras4rt` Higgsfield reel)* / **`COMMUNITY-REPORTED`** *(`@aras4rt` "Secrets of Giza" attribution)* / **`UNVERIFIED`** *(direct original-reel verification — Instagram login wall)*

Full audit and platform-block log: [2026-12-06_asset-provenance/README.md](../Evidence/2026-12-06_asset-provenance/README.md).

- **Multi-frame 3D consistency in Dec 4 Highlights (`VERIFIED` — [mask crop](../Evidence/2026-12-06_asset-provenance/highlight_spiral_mask_detail_crop.png)):** Inspecting both archived Dec 4 TikTok Highlight screenshots — **`NOTICE`** (`i.redd.it/8r3amoiv2m5i1.png`, `1220×2712`) and **`JOIN`** (`i.redd.it/xt0ixektem5i1.png`, `1179×2556`, QR decoded to `https://t.me/aeternumsecret`) — confirms the exact same **four concentric forehead spiral coils** (upper-right, upper-center, crown beneath hood hem, and left-temple coil, plus matching brow/nose-bridge seam and cheek scroll) rendered across **two distinct 3D camera angles and scales** (`~2×` closer profile in `JOIN`), with matched warm lantern specular reflections, soft hood drapery, and background-crowd occlusion. This is **strongly consistent with native frames of an AI-generated video** (unlike `@arcana.aeternum`'s flat static portrait overlay in §2).
- **Independent `@aras4rt` Higgsfield AI portfolio (`VERIFIED` — different reel):** Archived mirror `tw-rl.com` card `78575` (`2026-11-20T05:20:46Z`, 14 days before the Highlight) and passive `og:` check on `instagram.com/reel/Dc5zCC7IoCI/` (`2026-09-05`, `105K likes`) confirm `@aras4rt` creates `"mythology / made with @higgsfield.ai"` reels — though `Dc5zCC7IoCI` depicts a monochrome horned warrior in an ocean whirlpool, **not** *"Secrets of Giza"*. YouTube visualizer `uLebtP4skxQ` separately credits `"AI Visuals by @aras4rt"`.
- **Attribution caveat & Instagram login wall (`COMMUNITY-REPORTED` / `UNVERIFIED`):** All public claims linking the Highlight specifically to `@aras4rt` / ***"Secrets of Giza"*** trace to **one** `r/ArcanaAeternum` post (`1yd01ql`, `2026-12-04T21:32:51Z`) with **no Instagram Reel URL or shortcode attached**. Direct verification of the source reel is **platform-blocked** unauthenticated (`instagram.com/aras4rt/` serves `httpErrorPage`; `yt-dlp` fails; `"aras4rt" "secrets of giza" -reddit` returns `0` results; Wayback CDX `HTTP 503`; TikTok `@aras4rt` private; Higgsfield `404`; Behance/ArtStation `403`). A signed-in human investigator can close this lead by locating the exact `instagram.com/reel/<SHORTCODE>/` inside the Instagram app.
- **Uninvolved creator note:** Nothing connects `aras4rt` (or `Zack D. Films`) to operating Arcana Aeternum; both are treated strictly as uninvolved third-party source creators.
