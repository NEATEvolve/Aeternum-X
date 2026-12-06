# Clues & Transmissions

This file catalogs all documented content mechanics, hidden layers, encoded transmissions, captions, Telegram notices, and asset provenance across the Arcana Aeternum network as of **December 6, 2026**.

## 1. Invitation Card & Format

**Status:** `CORROBORATED`

Almost every video follows a bait-and-switch short-form template optimized for TikTok watch time:

1. Opens with a reposted viral clip or 3D animated short (riddles, survival stories, odd facts). Examples logged include a dog, a body bag, food smuggling, a bullet ricochet, a tsunami baby clip, a revolving door, and a 44-second cruise ship taking on water. At least one clip retains a **Zack D. Films** logo. Clips typically cut off before their resolution.
2. Transitions to a wax-sealed envelope (eye-in-a-triangle seal) colored by account (**Black** = `@arcana.aeternum`, **Red** = `@initium.aeternum`, **Gold** = `@codex.aeternum`). Most uploads place the envelope at the end; the Dec 5 cruise-ship clip placed it **mid-video**.
3. Opens to display:

```text
THIS IS YOUR OFFICIAL INVITATION
JANUARY 1ST, 6PM GMT
FEW ARE CALLED TO SEEK.
FEWER STILL SHALL ENTER.
```

Notes:
- **Scriptural echo:** Paraphrases Matthew 22:14 (*"many are called, but few are chosen"*) and Luke 13:24 (the narrow door). Compare with `xiii.sol`'s direct citation of `M:22:14` in [Hypotheses & Precedent](Hypotheses-And-Precedent.md).
- **Countdown time change:** Older black-envelope videos used gold script and listed **8:00 PM GMT**. Newer uploads switched to typewriter text and **6:00 PM GMT**, accompanied by the caption `ACCEPT // OR REGRET CLOCK STATUS: UPDATED`. `@codex.aeternum` videos also list `6PM GMT`.

---

## 2. Hidden Layer 1 — The Gold-Masked Figure

**Status:** `VERIFIED` *(confirmed across **7 / 7** audited `@arcana.aeternum` clips; earlier clips remain `COMMUNITY-REPORTED`)*

Observed **only** in `@arcana.aeternum` (black envelope) videos so far. Comparing **seven** raw downloads proves it is **not** custom 3D placement per clip—it is a **single static portrait image** (a figure seated in a leather armchair wearing a dark suit, black gloves resting on the armrests, white shirt, crimson red tie, and smooth metallic gold full-face mask, candelabra on the left) pinned at the **exact same top-center coordinates** during **`~3–9 s`** using low-opacity `Screen`/additive blending (in `Newest.m4v` at `07–09 s`, the bright forehead glint, red tie, and candelabra dots visibly overlay the foreground person's dark shirt and arm directly):

| Clip | Placement / Status |
| --- | --- |
| Food smuggling | Seated at the table behind the family *(community-reported)* |
| Bullet ricochet | Behind the water tower, and on a distant target board *(community-reported)* |
| Tsunami baby | Standing in the water behind the people in the waves *(community-reported)* |
| Revolving door (`Transmission-7A-14.m4v`, `29.98 s`, `vid:...dc65jk`) — **`VERIFIED`** | Fixed center-top (`~5–9 s`); previously described as *"behind the glass of the side door"*, but left-shoulder reflection dots spill over the opaque metal door frame at `07.0 s` |
| Ostrich-egg drilling (`Transmission-7A-17.m4v`, `36.57 s`, `vid:...dc9gs6`) — **`VERIFIED`** | Fixed center-top (`~5–9 s`), behind auto-cutout foreground subject |
| Cruise ship (`Cruise-Ship.m4v`, Dec 5, `44.14 s`, `vid:...dca16s`) — **`VERIFIED`** | Fixed center-top (`~5–9 s`), leather armchair & gloved hands clearly visible at `05.0 s` |
| Hospital morgue / "body-bag" (`Download.m4v`, `29.53 s`, `vid:...dca742`) — **`VERIFIED`** | Fixed center-top (`~3–9 s`), clearly visible at `07.0 s` (light-switch wall) and `09.0 s` (`ZACK D. HOSPITAL` facade); faint forehead ghosting at `03–06 s` |
| Dog / wheelchair (`Dog2.m4v`, `29.53 s`, `vid:v12044gd...dca4m2`) — **`VERIFIED`** | Fixed center-top (`~3–9 s`, faint forehead glint) |
| Puppy / prosthetics (`Dog1.m4v`, `29.53 s`, `vid:...dcak3c`) — **`VERIFIED`** | Fixed center-top (`~3–9 s`, visible at `06.0 s`, `09.0 s`) |
| Tractor / rope (`Newest.m4v`, Dec 6, `29.53 s`, `vid:...dcap5o`) — **`VERIFIED`** | Fixed center-top (`~3–9 s`; at `07–09 s`, forehead glint, tie, and sparkles blend directly across the character's dark shirt & arm) |

No confirmed sightings have been logged on `@initium.aeternum` (red) or `@codex.aeternum` (gold) videos as of the Dec 4 tracker snapshot.

---

## 3. Hidden Layer 2 — Base64 Transmissions

**Status:** **Both `[TRANSMISSION // 7A-14]` and `[TRANSMISSION // 7A-17]` are now `VERIFIED` first-hand** for both raw in-video pixels and Base64 decoding ([`7A-14` crop](../Evidence/2026-12-06_transmission-7a-14/t14_b64_averaged_25_29s.png), [`7A-17` crop](../Evidence/2026-12-06_three-video-comparison/t17_b64_averaged_27_29s.png)).

Faint text overlays placed beneath the opening envelope on `@arcana.aeternum` (black envelope) uploads. Reproduce all decodes and the OCR audit locally with:

```powershell
python tools\decode_transmissions.py
```

### `[TRANSMISSION // 7A-14]` (~Nov 28 onward — `VERIFIED` in video)

Verified pixel-for-pixel via a 122-frame average (`25.5–29.5 s`) from `Transmission-7A-14.m4v` (`vid:...dc65jk`). Enters with a red/white vertical chromatic-glitch fade (`22.0 s`), rendered **center-aligned** at low opacity (max raw luma `45.9 / 255`, ~`18%`) with plaintext footer `// END OF TRANSMISSION`:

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

### `TRANSMISSION // 7A-15` and `7A-16`

**Status:** **NOT FOUND.** Neither identifier has been documented on `@arcana.aeternum`, `@initium.aeternum`, or `@codex.aeternum` yet.

### `[TRANSMISSION // 7A-17]` (Dec 1 onward — `VERIFIED` in video)

Verified pixel-for-pixel via a 62-frame average (`27–29 s`) from `Transmission-7A-17.m4v` (`vid:...dc9gs6`; enters with a red/white vertical chromatic-glitch fade at `22–23 s`, includes square brackets around `[TRANSMISSION // 7A-17]`):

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

## 4. Hidden Layer 3 — Bullet Ricochet Clip Details

**Status:** `COMMUNITY-REPORTED` *(origin unconfirmed)*

The community tracker flags two additional details in `@arcana.aeternum`'s bullet-ricochet video:
- Shooting targets carry the **eye-in-a-triangle** symbol (matching the envelope wax seals) on the chest.
- Shooting-range boards display alphanumeric identifiers:
  - `8432 · P10325023 · 01`
  - `2B · 10325011`
  - `10325023 · 01`

These strings are **not** valid Base64 payloads. It is currently **unknown** whether the numbers were inserted by the `@arcana.aeternum` editor or come from the underlying original 3D animation texture. Comparing against the source animation will immediately settle this.

---

## 5. Audio / Spectrogram Lead (`"HEAR THE WIND."`)

**Status:** `VERIFIED` *(**7** clips audited across 3 distinct audio eras! See [Spectrogram v1 drop](../Evidence/2026-12-06_hear-the-wind-spectrogram/README.md), [Spectrogram v2 hidden-text drop](../Evidence/2026-12-06_spectrogram-v2-hidden-text/README.md), [3-video matrix](../Evidence/2026-12-06_three-video-comparison/README.md), and [`7A-14` drop](../Evidence/2026-12-06_transmission-7a-14/README.md).)*

### Three-Era Audio Evolution (Ordered by TikTok `vid`)

1. **Era 1 — Bare template SFX (`-98.7 dB` quiet wing):** `Transmission-7A-14.m4v` (`...dc65jk`), `Transmission-7A-17.m4v` (`...dc9gs6`), `Cruise-Ship.m4v` (`...dca16s`). No spectrogram.
2. **Era 2 — Spectrogram v1 (`-67.1 dB` quiet wing, wide pyramid only):** `Dog2.m4v` (`v12044gd...dca4m2` — note different ingest shard prefix) and `Download.m4v` (`...dca742`, morgue / body bag, `"HEAR THE WIND."`). Identical audio (`r = 0.99802`).
3. **Era 3 — Spectrogram v2 (`-70.05 dB` quiet wing, unobstructed left pyramid + hidden 5-row English quote!):** `Dog1.m4v` (`...dcak3c`, puppy prosthetics) and `Newest.m4v` (`...dcap5o`, Dec 6 tractor clip). Identical audio (`r = 0.995959`).

### Spectrogram v2 Hidden Message (`Dog1.m4v` & `Newest.m4v`, `24.1–28.8 s`)

Compressing the pyramid to the left (`20.4–23.8 s` — completely unobstructed by the `23.6–26.2 s` paper-slide SFX!) leaves room on the right for bold all-caps text spaced every **`~2,024 Hz`** (`1,055 Hz` row height):

```text
[Row 5 | ~10.25–11.31 kHz]  <OBSCURED BY 32 kb/s HE-AACv2 SBR — real energy present (-76.5 dB)>
[Row 4 |  ~8.23– 9.28 kHz]  <OBSCURED BY 32 kb/s HE-AACv2 SBR — real energy present (-71.2 dB)>
[Row 3 |  ~6.20– 7.30 kHz]  [~7–8 chars] [H]OW IT           (PARTIAL — split at 6.89 kHz SBR wall)
[Row 2 |   4.18– 5.23 kHz]  VANISHES WHEN THE               (VERIFIED — core AAC)
[Row 1 |   2.15– 3.21 kHz]  SUBJECT IS AUTHORITY.           (VERIFIED — core AAC, trailing period)
```

- **Why Rows 4–5 show distorted repeats of Rows 1–2:** In `32 kb/s HE-AACv2`, SBR overwrites fine glyphs above **`6.89 kHz`** with `+8 QMF` (`+5,512.50 Hz`) copies (`1D profile corr = +0.7993`). Excess energy above `8.85 kHz` (`28.0–28.35 s`) and `10.85 kHz` — plus near-equal amplitude (`-71.2 dB` vs `-70.6 dB`) — proves **real text originally sat in Rows 4 & 5**. A higher-bitrate **`AAC-LC` (`128+ kb/s`)** desktop/web stream is required to recover Rows 3–5 cleanly.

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

## 6. Logged Caption Progression

**Status:** `CORROBORATED` *(early list via Dec 4 Google Doc; Dec 5 updates via `r/ArcanaAeternum`)*

1. `"Accept or Regret."`
2. `"ACCEPT // OR REGRET CLOCK STATUS: UPDATED"`
3. `"Accept or Regret the choice is yours."`
4. `"Its now or never."`
5. `"Accept and know the truth."`
6. *(Dec 5, cruise-ship upload)* `"We Hear You. Follow to accept the invitation check highlight to join."`
7. *(Dec 5, updated caption)* `"HEAR THE WIND."`

---

## 7. Reported Direct Message Reply

**Status:** `UNVERIFIED` *(via search-indexed `r/ArcanaAeternum` discussion; no screenshot archived)*

Users messaging the official TikTok account reportedly received:

> *"For what you see is the veil. What lies beneath is the trail. The obvious is the noise. What remains hidden is the choice."*

---

## 8. Telegram Channel (`t.me/aeternumsecret`)

**Status:** `VERIFIED` *(Unbroken feed, profile info, Posts 1–3, **and the in-video gold QR outro card** captured & verified `2026-12-06`; see [Telegram captures](../Evidence/2026-12-06_telegram-aeternumsecret/README.md) and [gold QR frame](../Evidence/2026-12-06_three-video-comparison/t17_qr_card_35s.png).)*

The standalone gold QR card appended to `Transmission-7A-17.m4v` (`30.0–36.5 s`, exact all-zero digital silence across `273,936` samples) was decoded directly via OpenCV (`cv2.QRCodeDetector`) to **`https://t.me/aeternumsecret`** (clean URL — no UTM tracking, shortener, or ManyChat ref parameter) and displays the identical gold pyramid-in-laurel-wreath emblem used as the Telegram avatar. On Dec 4, `@arcana.aeternum` also published a Highlight QR linking to the same channel (display name **Aeternum Secret**). By `2026-12-06 17:01 UTC` it had reached **`2,087` subscribers** (`13.4×` growth from `156` logged Dec 4 afternoon) with **`2,528` views** on Post 1 (~`1.21×` view-to-subscriber ratio, consistent with organic public-channel previews rather than obvious bot inflation).

- **Configuration:** One-way public broadcast channel (no linked discussion chat, comments, or listed admin DM handle).
- **Description (verbatim):** Matches the first two paragraphs of Post 1 word-for-word (*"This channel serves as the official source for announcements, Society updates, and information regarding upcoming events. All official notices, invitations, event schedules, and important communications will be published here first."*).
- **Continuity:** Full-thread capture confirms **exactly 3 visible posts** from channel creation through Dec 6 (no surviving posts between Dec 4 and Dec 6; Telegram allows silent admin deletion).

| Post | Posted (UTC) | Views (Dec 6) | ⭐ Stars | Summary |
| --- | --- | --- | --- | --- |
| 1 | `2026-12-04 06:43 UTC` | `2,528` | `52` | Declares channel the sole official source for announcements, Society updates, schedules, and invitations. Anything not issued or acknowledged there is unofficial. |
| 2 | `2026-12-04 09:50 UTC` | `2,510` | `36` | **Official TikTok Pages:** Confirms **only three** Invitation Gates (`arcana.aeternum`, `codex.aeternum`, `initium.aeternum`), mutually following each other. *"No fourth official page exists."* |
| 3 | `2026-12-06 16:15 UTC` | `403` *(~39 min)* | `11` | **`OFFICIAL NOTICE`:** States *"There will be **no Initiation on 10 December.**"* Labels any page claiming that date *"fraudulent."* Announces an **official Representative of the Society will appear between 15 and 20 December.** |

*(Note: Both paid Telegram ⭐ Star reactions — `99` Stars total across Posts 1–3 — and channel Star Gifts — `1 gift 💝` — are enabled.)*

### Linguistic & Timing Observations (Preliminary)

- **Day-month dating + `GMT`:** Post 3 writes **`10 December`** and **`between 15 and 20 December`** (DMY style typical of UK/European/international English), consistent with the invitations' `GMT` time zone.
- **Posting hours (`n = 3`):** `06:43 UTC`, `09:50 UTC`, and `16:15 UTC` — all fall inside UK/European daytime hours, though three posts is too small a sample to infer operator location.
- **Typography:** Curly apostrophes (`Society’s`) and crisp, formal cadence across Posts 2 and 3.

A companion TikTok story (**"Official Notice"**, `CORROBORATED`) echoes that only three official Invitation Envelopes exist (**Gold**, **Red**, and **Black**).

---

## 9. Recycled Visuals & Image Provenance

**Status:** `CORROBORATED`

The Dec 4 TikTok Highlight pairs the QR code with imagery of robed figures in gold masks standing before a pyramid at night. Within 24 hours, an `r/ArcanaAeternum` contributor traced that visual to Instagram digital artist **`aras4rt`**, lifted from an AI-generated mythological video titled ***"Secrets of Giza"*** created with **Higgsfield AI** (`higgsfield.ai`).

- **Caveat on the "spiral mask" theory:** The Dec 4 community tracker notes that one masked figure in each pyramid story frame wears a mask covered in engraved spirals and speculates it could mark a leader or rank. Because the pyramid scene itself appears to be repurposed from `aras4rt`'s *"Secrets of Giza"*, verify whether the spiral mask is native to `aras4rt`'s original video before attributing it to Arcana Aeternum lore.
- **Uninvolved creator note:** Nothing currently connects `aras4rt` (or `Zack D. Films`) to operating Arcana Aeternum; both appear to be uncredited sources of borrowed footage/imagery.
