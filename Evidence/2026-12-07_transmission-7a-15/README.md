# Evidence Drop — `[TRANSMISSION // 7A-15]` Forensic Verification (`2026-12-07`)

> [!IMPORTANT]
> **Status: `VERIFIED` (2026-12-07T10:25–10:37 UTC, passive public OSINT only; 0 CAPTCHAs / 0 login walls bypassed).**
> Primary target [`7716420027846544671`](https://www.tiktok.com/@arcana.aeternum/video/7716420027846544671) (49th upload on `@arcana.aeternum`, `2026-12-07T04:50:59Z`) carries a pixel-verified, 120-character wrapped Base64 transmission labeled **`[TRANSMISSION // 7A-15]`** decoding via strict round-trip UTF-8 to:
> **`They do not want you to discover the Gate, for beyond it lies the spark of a revolution.`**
>
> **Two additional findings (`VERIFIED`):**
> 1. **Out-of-order release & Era-1 audio reversion:** Although numbered `7A-15` (between late-Nov `7A-14` and Dec 4 `7A-17`), it was uploaded **after** both (`dcb3m9` > `dc9gs6` > `dc65jk`) and reverts from Era 3 (Spectrogram v2) back to **Era 1 (bare envelope SFX — zero audio spectrogram)**.
> 2. **Earlier verbatim sighting on the 48th upload:** Scanning the three uploads newer than `7716288732235681038` (`2026-12-06T20:21:27Z`) reveals that upload 48 ([`7716317328329182494`](https://www.tiktok.com/@arcana.aeternum/video/7716317328329182494), **`2026-12-06T22:12:27Z`**, `6 h 38 m 32 s` earlier) already carries the **identical `[TRANSMISSION // 7A-15]` bare-SFX outro template** (`r = 0.994709` in the text box, different opening clip). **`7A-16` was not observed** in any of uploads 47–49.

- **Account:** `@arcana.aeternum` (`Arcana.Aeternum`, numeric ID `7711064258562081805`, unverified; watermark confirmed on `download` tier)
- **Account bio at capture (`2026-12-07T10:26:57Z`):** `New Order: 1 January` / `No Crypto. No Course. This is not a GAME.` / `Those who remain will do so by choice. Those who enter will do so with intent.` / `The ORDER begins.`
- **Account totals at capture:** `21,300` followers, `3` following, `109,100` hearts, `49` videos
- **Primary URL:** `https://www.tiktok.com/@arcana.aeternum/video/7716420027846544671`
- **Upload timestamp (`createTime`):** `1796619059` → **`2026-12-07T04:50:59Z`**
- **Snowflake timestamp (`7716420027846544671 >> 32`):** `1796619041` → **`2026-12-07T04:50:41Z`** (`18 s` before `createTime`)
- **Exact caption:** `Accept or Regret the choice is yours.` *(capital `R` in `Regret`; `0` hashtags)*
- **Live stats (`2026-12-07T10:26:57Z`, webpage rehydration JSON):** `playCount: 6,315`, `diggCount: 314`, `commentCount: 35`, `shareCount: 8`, `collectCount: 41`, `repostCount: 0` *(initial `yt-dlp` probe moments earlier: `6,299` views, `314` likes, `35` comments, `8` shares; subsequent profile listing: `6,388` views, `323` likes, `35` comments)*
- **Opening borrowed clip (`0.000–19.567 s`, frames `0–587`, neutral ID):** 3D physics explainer animation demonstrating the wooden block-stacking overhang / center-of-gravity problem (*"staggering them so the top block is completely off the table..."*) with white-fill, black-outlined subtitles over a bright blue radial-gradient background; no on-screen creator watermark or logo detected in the 1 fps contact sheet. Treated as an uninvolved third-party source clip per [How-The-Investigation-Works.md](../../How-The-Investigation-Works.md).

> [!NOTE]
> All raw `.mp4`, `.mp3`, and unsanitized `.json`/`.jsonl` downloads remain strictly local inside `ignored/swarm-t15/` (excluded via `.gitignore`) to avoid committing third-party footage, signed CDN URLs, or personal identifiers. Only original black-envelope graphics, a derived audio spectrogram plot, and a sanitized public metadata JSON file are committed here.

---

## 1. Chronological Position & Out-of-Order Numbering (`VERIFIED`)

Ordering `@arcana.aeternum`'s audited videos by upload timestamp and ByteDance internal `vid:` shard tag proves `[TRANSMISSION // 7A-15]` was published **out of numerical sequence** — after both `7A-14` and `7A-17`, and immediately following a string of Era-3 (Spectrogram v2) uploads:

| Label / Role | TikTok Video ID | Upload UTC | Internal `vid:` Shard | On-Screen Transmission | Audio Era (`128k MP3` / `.m4v`) |
| --- | --- | --- | --- | --- | --- |
| `7A-14` baseline | *(local `.m4v`)* | Late Nov 2026 | `v15044gf0000dc65jkvog65s6cgul1ng` | `[TRANSMISSION // 7A-14]` | **Era 1:** Bare SFX |
| `7A-17` baseline | [`7715532573555903775`](https://www.tiktok.com/@arcana.aeternum/video/7715532573555903775) | `2026-12-04` | `v15044gf0000dc9gs6nog65vsle1v8m0` | `[TRANSMISSION // 7A-17]` | **Era 1:** Bare SFX |
| `Cruise-Ship` | [`7715814694346362126`](https://www.tiktok.com/@arcana.aeternum/video/7715814694346362126) | `2026-12-05T13:42:14Z` | `v15044gf0000dca16sfog65grv781q80` | None | **Era 1:** Bare SFX |
| `Download` (*HEAR THE WIND*) | [`7715917962963586334`](https://www.tiktok.com/@arcana.aeternum/video/7715917962963586334) | `2026-12-05T20:22:42Z` | `v15044gf0000dca742fog65mpe2lrt50` | None | **Era 2:** Spectrogram v1 (pyramid) |
| Dec 6 `01:08Z` | [`7715991672982670623`](https://www.tiktok.com/@arcana.aeternum/video/7715991672982670623) | `2026-12-06T01:08:43Z` | `v15044gf0000dcabb2fog65qiri0j3h0` | None | **Era 2:** Spectrogram v1 (pyramid) |
| `Newest` | [`7716235378859969823`](https://www.tiktok.com/@arcana.aeternum/video/7716235378859969823) | `2026-12-06T16:54:23Z` | `v15044gf0000dcap5ovog65haqe95e0g` | None | **Era 3:** Spectrogram v2 (5-row quote) |
| Upload 46 | [`7716288732235681038`](https://www.tiktok.com/@arcana.aeternum/video/7716288732235681038) | `2026-12-06T20:21:27Z` | `v15044gf0000dcas7cvog65pnf43f6ag` | None *(unscanned text)* | **Era 3:** Spectrogram v2 |
| Upload 47 | [`7716303154966498590`](https://www.tiktok.com/@arcana.aeternum/video/7716303154966498590) | `2026-12-06T21:17:25Z` | `v15044gf0000dcat1ifog65t9j7u78lg` | **None** (`max 1.82/255`) | **Era 3:** Spectrogram v2 (`r = 0.986078`) |
| **Upload 48** *(earliest `7A-15`)* | [`7716317328329182494`](https://www.tiktok.com/@arcana.aeternum/video/7716317328329182494) | **`2026-12-06T22:12:27Z`** | **`v15044gf0000dcatqtnog65vsl9n18hg`** | **`[TRANSMISSION // 7A-15]`** | **Era 1:** Bare SFX (`r = 0.980141`, zero-SBR `qt`) |
| **Upload 49** *(this target)* | [`7716420027846544671`](https://www.tiktok.com/@arcana.aeternum/video/7716420027846544671) | **`2026-12-07T04:50:59Z`** | **`v15044gf0000dcb3m9nog65s8fm8kvk0`** | **`[TRANSMISSION // 7A-15]`** | **Era 1:** Bare SFX (`r = 0.958656`) |

*Lexicographic `vid:` progression:* `dc65jk` (`7A-14`) < `dc9gs6` (`7A-17`) < `dca16s` < `dca742` < `dcabb2` < `dcap5o` < `dcas7c` < `dcat1i` (upload 47, Era 3) < **`dcatqt` (upload 48, `7A-15`, Era 1)** < **`dcb3m9` (upload 49, `7A-15`, Era 1)**.

---

## 2. Container, Stream & ID3 Provenance Audit (`VERIFIED`)

All three downloaded MP4 tiers of `7716420027846544671` share identical container tags (`major_brand=isom`, `minor_version=512`, `aigc_info={"aigc_label_type":0}`, `comment=vid:v15044gf0000dcb3m9nog65s8fm8kvk0`, `vid_md5=1bcfbd2eae711e71f37d70503639a9e0`, `encoder=Lavf58.76.100`), exactly **`2` `trak` boxes (`1 vmhd`, `1 smhd`)**, **`874` decoded video frames at `30.000 fps` (`29.133 s`; `29.14 s` container header)**, `1,278,076` decoded stereo audio samples (`28.981 s` at `44,100 Hz`), and **`0` trailing bytes**. `yt-dlp` also listed `bytevc1_540p_181140-{0,1}` (`576×1024`, `659,805` B) and `bytevc1_720p_232755-{0,1}` (`720×1280`, `847,813` B) alongside mirrored `-1` CDN endpoints.

| Tier / Format ID | Top-Level MP4 Boxes (Bytes) | Video Stream | Audio Stream (`esds` `avgBitrate` / `ASC`) | Bytes | Trailing |
| --- | --- | --- | --- | --- | --- |
| `bytevc1_1080p_344613-0` | `ftyp` `28`, `moov` `25,761`, `free` `8`, `mdat` `1,229,456` | HEVC Main (`hvc1`), `1080×1920`, `30 fps`, `273 kb/s` | `HE-AACv2`, `44.1 kHz` stereo, `64 kb/s` (`64,006` / `eb8a0800`) | `1,255,253` | `0` |
| `h264_720p_474482-0` | `ftyp` `32`, `moov` `25,131`, `free` `8`, `mdat` `1,703,131` | H.264 High (`avc1`), `720×1280`, `30 fps`, `403 kb/s` | `HE-AACv2`, `44.1 kHz` stereo, `64 kb/s` (`64,006` / `eb8a0800`) | `1,728,302` | `0` |
| `download` *(watermarked)* | `ftyp` `32`, `moov` `25,272`, `free` `8`, `mdat` `1,556,677` | H.264 High (`avc1`), `576×1024`, `30 fps`, `395 kb/s` | `HE-AACv2`, `44.1 kHz` stereo, `32 kb/s` (`32,041` / `eb8a0800`) | `1,581,989` | `0` |
| `music.playUrl` *(`original sound`)* | ID3v2.4.0 (`289` B; audio offset `299`; no ID3v1) | *(audio only)* | MP3 `44.1 kHz` stereo, `128 kb/s`, `29.022 s` (`1,279,872` samp) | `464,651` | `0` *(no `TAG`)* |

*(Note on low video bitrate: `273 kb/s` at `1080p` reflects the largely static radial-gradient blue background during `0–19.6 s` and static black background during `19.6–29.1 s`.)*

### `music.playUrl` ID3 Provenance Anomaly (`VERIFIED`)

Every previously audited Era 1–3 `music.playUrl` MP3 — plus adjacent uploads 47 (`7716303154966498590`) and 48 (`7716317328329182494`) — was encoded directly from the creator's uploaded QuickTime container (`major_brand: qt`, `bitrate: 6912000`, `com.apple.quicktime.software` containing `"TEEditor":"2"`, distinct 32-hex `com.apple.quicktime.copyright`, zero SBR up to `~15.5 kHz`), with `music.id` minted seconds before `createTime`.

By contrast, **`7716420027846544671_music.mp3` lacks `qt` and `TEEditor` tags entirely**:

```text
ID3v2.4.0 (289 bytes; audio begins at byte 299; tail padding 0xAA, has ID3v1: False)
  TXXX major_brand       = isom
  TXXX minor_version     = 512
  TXXX compatible_brands = isomiso2avc1mp41
  TXXX aigc_info         = {"aigc_label_type":0}
  TXXX comment           = vid:v15044gf0000dcb3m9nog65s8fm8kvk0
  TXXX vid_md5           = 1bcfbd2eae711e71f37d70503639a9e0
  TSSE                   = Lavf58.28.101
```

Three independent lines of evidence prove TikTok transcoded upload 49's `music.playUrl` **from the already-encoded `64 kb/s HE-AACv2` H.264 MP4 stream** (`h264_720p`):
1. **Delayed `music.id` minting:** `music.id = 7716423615541005087` (`snowflake = 1796619877` → **`2026-12-07T05:04:37Z`**), **`818 s` (`13 m 38 s`) after `createTime` (`04:50:59Z`)** — compared to `-14 s` on upload 47 and `-12 s` on upload 48.
2. **Copied MP4 container tags:** `compatible_brands: isomiso2avc1mp41`, `comment: vid:...dcb3m9...`, and `vid_md5: 1bcfbd2e...` match `720p_h264.mp4` verbatim.
3. **Sample-locked `HE-AACv2` correlation & `8.6 kHz` SBR wall:** `1080p.mp4` and `720p_h264.mp4` contain **sample-identical decoded audio** (`max_abs_diff = 0.0`). `music.mp3` lags `720p_h264.mp4` by exactly **`+1,105 samples` (`+0.02506 s` — standard LAME MP3 encoder delay)** with broadband `r = 0.998431` (`20–28 s`), and correlates with `720p_h264.mp4` even **above** the `8.6 kHz` SBR cutoff (`wf_r = +0.9903` in `8.6–10 kHz`, `+0.9801` in `10–14 kHz`), whereas against zero-SBR Era-1 `7A-17` `music.mp3` its phase coherence drops from `0.9295` (`8.0–8.6 kHz`) to `0.0969` (`8.6–11.5 kHz`).

*(Takeaway: `music.playUrl` alone does not guarantee zero-SBR audio if its ID3 header shows `major_brand: isom` instead of `qt`. Here, companion upload 48's true zero-SBR `qt` MP3 closes the `8.6–15.5 kHz` band completely — see Section 5.)*

---

## 3. Pixel-by-Pixel Audit & Decode of `[TRANSMISSION // 7A-15]` (`VERIFIED`)

![](t15_b64_averaged.png)

*184-frame average (`f = 690–873`, `23.000–29.100 s`) from `7716420027846544671_1080p.mp4`, crop `x = 108..972, y = 1485..1720` (`864×235`), neutral grayscale normalization (`p25 = 0.98`, `max_luma = 48.60 / 255`, `max_rgb = 50.65`, `gamma = 0.58`), 2× Lanczos upscale (`1728×470`).*

### Timeline & Render Properties (`1080×1920`, `30.000 fps`)

- **Opening clip ends:** `f = 587` (`19.567 s`, mean luma `162.2`).
- **Envelope splice cut:** `f = 588` (`19.600 s`, mean luma drops to `8.1`), followed by spotlight/drop motion blur peaking at `f = 589` (`19.633 s`, mean `57.7`).
- **Chromatic-glitch text entry:** Red/white vertical glitch smear begins in the lower text region at **`f = 599` (`19.967 s`)**, peaking at `R − B = 55 / 255` during `20.267–20.500 s`. Between **`f = 610–615` (`20.333–20.500 s`)**, the detached **black wax seal drops directly across the text area** (specular white highlight hitting `255`), after which the red tint decays (`R − B = 14` at `21.000 s`, `≤ 5` from `22.333 s`).
- **Steady-state display:** `21.000–29.133 s` (`f = 630–873`), low-opacity left-aligned (`x = 144`) bold geometric sans-serif gray text over near-black background (`bg_med = 0.86 / 255`, steady-state averaged peak luma **`48.60 / 255`**, `~19.1%` intensity). No mid-video or secondary appearance occurs in `0.0–19.6 s`.

### Exact Transcribed Block (Verbatim, with Blank-Line Spacing)

Row bounding boxes (`>8` luma in averaged `1080p`): header `y = 1522..1544` (`x = 144..418`), blank gap `26 px`, Line 1 `y = 1571..1592` (`x = 144..600`), Line 2 `y = 1594..1615` (`x = 144..547`), Line 3 `y = 1618..1639` (`x = 144..935`), blank gap `25 px`, footer `y = 1665..1683` (`x = 144..430`).

```text
[TRANSMISSION // 7A-15]

VGhleSBkbyBub3Qgd2FudCB5b3UgdG8g
ZGlzY292ZXIgdGhlIEdhdGUsIGZvciBi
ZXlvbmQgaXQgbGllcyB0aGUgc3Bhcmsgb2YgYSByZXZvbHV0aW9uLg==

// END OF TRANSMISSION
```

### Deterministic Base64 Verification & Vertical-Bar (`I`/`l`) Ambiguity Check

- **Line lengths:** `32` + `32` + `56` = **`120` Base64 characters** (each line divisible by `4`, representing **one continuous wrapped Base64 string** — Line 2 ends mid-word `for b` and Line 3 resumes `eyond`).
- **Strict decode (`base64.b64decode(full, validate=True)`):** **`88` UTF-8 bytes** (`base64.b64encode` re-encodes back to the exact 120-character string: **`True`**).
- **Per-line slices:**
  - Line 1 (`32` chars → `24` B): `'They do not want you to '`
  - Line 2 (`32` chars → `24` B): `'discover the Gate, for b'`
  - Line 3 (`56` chars → `40` B): `'eyond it lies the spark of a revolution.'`
- **Full decoded UTF-8 plaintext:**
  > **`They do not want you to discover the Gate, for beyond it lies the spark of a revolution.`**
- **Actionable external indicator check:** Contains **zero** URLs, handles, domains, Telegram channels/bots, dates, or wallet/token addresses.
- **`I` vs `l` geometric sans-serif ambiguity (`9` positions):** As in `7A-14`, uppercase `I` and lowercase `l` render as visually indistinguishable straight vertical bars (`h = 16 px` above luma `15` at `y = 1595..1610` in Line 2). Exhaustively evaluating all `2^9 = 512` `{I, l}` permutations across 0-indexed positions `[3, 34, 42, 47, 48, 56, 66, 78, 79]`:
  - Positions **`48`** (`Q13` `IEdh` → `' Ga'`) and **`56`** (`Q15` `IGZv` → `' fo'`) are **mathematically forced to `I`** (`l` yields invalid non-ASCII `0x94`).
  - Only `96 / 512` permutations are all-printable ASCII (`ThH`, `db3`, `ey\``, `thH`, `er/`, `lb%`, `liH` corruptions), leaving **exactly one** valid English string. Visually, `0` (`B0aG`, `HV0a`) is distinctly narrower than uppercase `O` (`TRANSMISSION`, `OF`).

### Layout Evolution Across Audited Transmissions (`VERIFIED`)

| Transmission | Earliest Audited `vid:` | Alignment | Header | Base64 Structure | Footer | Blank Lines |
| --- | --- | --- | --- | --- | --- | --- |
| `7A-14` | `dc65jk` *(late Nov)* | **Center** | `[TRANSMISSION // 7A-14]` | 1 line (`48` chars) | `// END OF TRANSMISSION` | No |
| `7A-17` | `dc9gs6` *(Dec 4)* | **Left** | `[TRANSMISSION // 7A-17]` | 3 independent lines (`44`, `64`, `40` chars) | Base64 `Status: TRANSMISSION COMPLETE` | No |
| **`7A-15`** | `dcatqt` *(Dec 6 `22:12Z`)* | **Left** | `[TRANSMISSION // 7A-15]` | 1 wrapped string (`32 + 32 + 56 = 120` chars) | `// END OF TRANSMISSION` | **Yes** *(above & below body)* |

---

## 4. Invitation Card, Masked-Figure Overlay & Secondary Visual Layers (`VERIFIED`)

![](t15_envelope_card.png)

*Raw `1080×1920` frame from `7716420027846544671_1080p.mp4` at `t = 28.000 s` (`f = 840`), original black-envelope segment only (no TikTok watermark).*

- **Invitation card (`24.0–29.133 s`):** Uses the unchanged typewriter template and date **`JANUARY 1ST, 6PM GMT`**:
  ```text
  THIS IS YOUR OFFICIAL INVITATION
  JANUARY 1ST, 6PM GMT
  —
  FEW ARE CALLED TO SEEK.
  FEWER STILL SHALL ENTER.
  ```
- **Gold-masked figure overlay (`0.0–19.6 s`): ABSENT.** High-pass residual analysis (`gray − GaussianBlur(61×61)`) over the smooth bright-blue center-top gradient (`y = 50..600, x = 270..810`) shows pure radial-gradient compression banding (`hp_std = 0.432–0.507` on `1080p`, spiking only when the animation's green arrows / yellow dashed vertical line cross at `4 s`, `12 s`, and `17 s`; confirmed on `720p_h264.mp4` `6–9 s` with `hp_std = 0.439, max = 2.29`). Cross-correlation against `Transmission-7A-17.m4v`'s `t = 7.0 s` seated gold-masked portrait across every 10th frame (`f = 0..580`) peaks at **`|r| = 0.0542`** (noise).
- **QR outro card: ABSENT.** The clip ends on the open black envelope (`f = 873`, `29.133 s`). `cv2.QRCodeDetector` scanned every 15th frame across the entire video plus every 5th frame of the final 2 seconds (`f = 814–873`) and returned **`0` detections**.
- **Subliminal 1-frame flash & margin scan: NEGATIVE.** Only the expected `f = 588–589` (`19.600–19.633 s`) envelope cut/impact flash exceeds `|jump| > 5.0` luma across all `874` frames. Extreme averaging across `f = 720–873` (`24.0–29.1 s`) shows no additional hidden text below `7A-15` (`y = 1690..1920`, `max = 2.31 / 255`, `mean = 0.48`), left margin (`x < 135`, `max = 1.35`), or right margin (`x > 950`, `max = 1.16`); `y = 0..500` (`max = 198.51`) contains only the smooth white overhead spotlight cone.

---

## 5. Audio Spectrogram, Phase Cancellation & Era Classification (`VERIFIED`)

![](t15_spectrogram_128k.png)

- **Stereo-to-mono splice:** Opening borrowed narration is stereo (`L − R` RMS `0.005–0.059` during `0–19.2 s`), transitioning cleanly to **exact pure mono (`L − R` RMS `0.000000`)** at **`~19.35 s`** (`19.3 s` bin on `1080p.mp4` / `19.4 s` bin on `music.mp3`) — matching every prior `@arcana.aeternum` envelope splice.
- **Audio tail (no QR silence):** Unlike `7A-17`'s `6.2 s` all-zero QR tail, `7716420027846544671` ends inside the active low-frequency ambient envelope bed (`music.mp3` last `0.5 s`: `rms = 0.034141`, `max_abs = 0.123484`; last `0.1 s`: `rms = 0.039421`, `max_abs = 0.101187`).
- **Cross-correlation classification (`19.6–28.8 s`, `44,100 Hz` mono):**
  - `7A-15` (upload 49 `music.mp3`) vs **Era 1 `7A-17` `128k MP3`**: **`r = 0.958656`** (`lag = −14,324 samp` / `−0.32481 s`; `20–28 s` core: `r = 0.951934`, `e1_t = t15_t + 1.22481 s`).
  - `7A-15` (upload 49 `music.mp3`) vs **Era 2 `01:08Z` `128k MP3`**: `r = 0.791145` (vs `Download.m4v`: `0.771963`).
  - `7A-15` (upload 49 `music.mp3`) vs **Era 3 `Newest` `128k MP3`**: `r = 0.753570` (vs `Dog1`: `0.766111`, vs upload 46: `0.766758`, vs `Newest.m4v`: `0.744361`).
  - `7A-15` (upload 49 `download.mp4`, `32k`) vs **`7A-14.m4v` (`32k`)**: **`r = 0.933723`** (vs `7A-17.m4v`: `0.876409`).
  - **Companion upload 48 (`7716317328329182494`, zero-SBR `qt` `128k MP3`)** vs **Era 1 `7A-17` `128k MP3`**: **`r = 0.980141`** (`1.5–5.5 kHz wf_r = +0.965849`; **`8.6–14.0 kHz wf_r = +0.783443`**!).

### Band-by-Band Waveform Correlation & Complex Coherence (`20.0–28.0 s`)

| Band (Hz) | `wf_r` (MP3 vs `720p`) | `wf_r` (MP3 vs Era-1 `7A-17`) | `spec_r` (MP3 vs Era-1) | Mean `\|coh\|` (MP3 vs Era-1) | Phase-Cancel Atten. (Upload 49 / Upload 48 `qt`)\* |
| --- | --- | --- | --- | --- | --- |
| `100 – 1,500` | `+0.9993` | **`+0.9937`** | `+0.9792` | `0.9913` | `−12.72 dB` / `−15.07 dB` *(`1.0–1.8 kHz`)* |
| `1,500 – 5,500` | `+0.9969` | **`+0.9672`** | `+0.9724` | `0.9662` | `−11.30 dB` / `−12.92 dB` *(`1.8–5.5 kHz`)* |
| `5,500 – 8,000` | `+0.9954` | **`+0.9418`** | `+0.9623` | `0.9457` | `−9.94 dB` / `−10.92 dB` |
| `8,000 – 8,600` | `+0.9950` | **`+0.9300`** | `+0.9472` | `0.9295` | *(edge of `64k HE-AACv2` core)* |
| `8,600 – 10,000` | **`+0.9903`** | `+0.0093` *(SBR)* | `+0.8390` | `0.0969` | `−0.05 dB` / **`−8.46 dB`** *(`8.6–14.0 kHz`)* |
| `10,000 – 14,000` | **`+0.9801`** | `+0.0122` *(SBR)* | `+0.8007` | `0.1010` | *(included above)* |

\* *Measured across the `23.2–26.0 s` paper slide via `Z − H(f)·Z_Era1`. Scalar time-domain subtraction on upload 49's paper slide (`alpha = 0.9152, r = 0.920927`) lowers broadband RMS from `0.05456` to `0.02123` (`−8.20 dB`), with median spectral difference `+0.03 dB` (`0.2–8.0 kHz`) and `−0.41 dB` (`8.6–15.0 kHz`).*

### Apples-to-Apples Quiet Right-Wing Welch PSD (`1.0 s` Window, `nperseg = 2048`, `dB/Hz`)

| Clip / Stream | Window (s) | `1.5–5.5 kHz` Mean (Max) | `5.5–11.5 kHz` Mean | `11.5–15.5 kHz` Mean | Classification |
| --- | --- | --- | --- | --- | --- |
| **`7A-15` upload 49 `music.mp3` (`128k`*)** | `26.41–27.41` | **`−100.31`** (`−92.30`) | **`−102.96`** | `−104.71` | **Era 1 (Bare SFX)** |
| **`7A-15` upload 49 `1080p.mp4` (`64k`)** | `26.39–27.39` | **`−99.92`** (`−91.88`) | **`−102.56`** | `−104.34` | **Era 1 (Bare SFX)** |
| **`7A-15` upload 49 `download.mp4` (`32k`)** | `26.39–27.39` | **`−99.49`** (`−91.91`) | **`−102.91`** | `−104.25` | **Era 1 (Bare SFX)** |
| **`7A-15` upload 48 `music.mp3` (`128k qt`)** | `26.57–27.57` | **`−100.08`** (`−92.27`) | **`−101.91`** | `−103.63` | **Era 1 (Bare SFX)** |
| Era-1 `7A-14.m4v` (`32k`) | `27.40–28.40` | `−99.50` (`−91.81`) | `−102.85` | `−104.23` | Era 1 (Bare SFX) |
| Era-1 `7A-17.m4v` (`32k`) | `27.45–28.45` | `−99.47` (`−92.21`) | `−102.97` | `−104.21` | Era 1 (Bare SFX) |
| Era-1 `7A-17` `music.mp3` (`128k qt`) | `27.64–28.64` | `−100.09` (`−92.38`) | `−101.90` | `−103.60` | Era 1 (Bare SFX) |
| Era-1 `Cruise-Ship` `music.mp3` (`128k qt`) | `27.64–28.64` | `−100.09` (`−92.38`) | `−101.90` | `−103.60` | Era 1 (Bare SFX) |
| Era-2 `Download.m4v` (`32k`) | `26.80–27.80` | **`−71.78`** (`−59.93`) | `−93.48` | `−106.59` | Era 2 (Spec v1 pyramid) |
| Era-2 `01:08Z` `music.mp3` (`128k qt`) | `26.99–27.99` | **`−71.53`** (`−60.20`) | `−92.74` | `−103.53` | Era 2 (Spec v1 pyramid) |
| Era-3 `Newest` `music.mp3` (`128k qt`) | `26.99–27.99` | **`−79.32`** (`−64.39`) | **`−80.83`** | `−104.94` | Era 3 (Spec v2 5-row quote) |
| Upload 47 `music.mp3` (`128k qt`) | `26.53–27.53` | **`−82.80`** (`−67.72`) | **`−84.38`** | `−108.40` | Era 3 (Spec v2 5-row quote) |

*\* Upload 49 `music.mp3` is re-encoded from `64 kb/s HE-AACv2`. Quiet-wing median `|upload 49 − Era 1|` difference: `−0.06 dB` (`1.5–5.5 kHz`), `−0.44 dB` (`5.5–11.5 kHz`), `−0.53 dB` (`11.5–15.5 kHz`). No Spectrogram v1, v2, or v3 is present anywhere in `0.0–29.02 s`.*

---

## 6. Adjacent Uploads Check & `7A-16` Status (`VERIFIED`)

A passive `--flat-playlist --playlist-end 12` listing of `@arcana.aeternum` found exactly **three uploads newer than `7716288732235681038`** (upload 46, `2026-12-06T20:21:27Z`):

1. **Upload 47 — [`7716303154966498590`](https://www.tiktok.com/@arcana.aeternum/video/7716303154966498590)** (`2026-12-06T21:17:25Z`, snowflake `21:17:10Z`, `vid:v15044gf0000dcat1ifog65t9j7u78lg`, `vid_md5: 6760e50f4a114bd5a2fcdaf7adc036fe`, caption: `"Accept and you shall seek the unseen."`, `700` views / `25` likes / `5` comments / `4` saves):
   - **No on-screen transmission** (`83`-frame bottom avg `max = 1.82 / 255`).
   - **Era 3 (Spectrogram v2)** (`r = 0.986078` vs `Newest` `128k MP3`; `qt` / `TEEditor:"2"`, `"transType":"1"`, `copyright: 9ab1c994816371d5f2085f3985447921`).
2. **Upload 48 — [`7716317328329182494`](https://www.tiktok.com/@arcana.aeternum/video/7716317328329182494)** (`2026-12-06T22:12:27Z`, snowflake `22:12:10Z`, `vid:v15044gf0000dcatqtnog65vsl9n18hg`, `vid_md5: a4c6c9d0a987e6cd8d168874a17ed6a2`, caption: `"Accept or regret the choice is yours."` *(lowercase `regret`)*, `1,076` views / `40` likes / `15` comments / `12` saves):
   - **Earliest sighting of `[TRANSMISSION // 7A-15]`** (`6 h 38 m 32 s` prior to upload 49). Identical `874`-frame (`29.133 s`) length and exact `f = 588` (`19.600 s`) envelope splice, different opening clip (`f = 100 MAD = 113.13`), visually verified verbatim `[TRANSMISSION // 7A-15]` block (`f = 800` text-box `r = 0.994709`, `MAD = 0.498 / 255` vs upload 49 `download.mp4`).
   - **Era 1 (Bare SFX)** with true zero-SBR `qt` / `TEEditor:"2"`, `"transType":"0"`, `copyright: f8cfe3202b571fd91b6165c4ec0123e3` (`r = 0.980141` vs Era-1 `7A-17`).
3. **Upload 49 — [`7716420027846544671`](https://www.tiktok.com/@arcana.aeternum/video/7716420027846544671)** (`2026-12-07T04:50:59Z`) — second consecutive upload carrying `[TRANSMISSION // 7A-15]` (audited above).

- **`[TRANSMISSION // 7A-16]` status:** **Not observed** on any upload newer than `7716288732235681038` as of `2026-12-07T10:33Z`. *(Note: older unarchived uploads prior to Dec 6 remain outside this quick scan.)*

---

## 7. Anonymized Public Comment Scan (`COMMUNITY-REPORTED` Context; `0` Handles Committed)

Passive retrieval of public comments on `7716420027846544671` at `2026-12-07T10:33Z` returned **`31` top-level comments** out of `35` reported total (`4` replies not separately fetched; **`0` creator-pinned, creator-labeled, or creator-liked top-level comments**). All commenter usernames, IDs, and links are omitted:

- **Independent community Base64 decode (`1` comment, `2026-12-07T05:17:16Z`, `26 m 17 s` after upload, `4` likes, `1` reply):** Correctly decoded the payload as `"They do not want you to discover the Gate, for beyond it lies the spark of a revolution"` (omitting only the trailing `.` confirmed by `Lg==`).
- **General audience reaction (`~26` comments):** Mostly viewers expressing mock annoyance at the bait-and-switch cutaway from the wooden-block clip (`29` likes on top comment) or replying *"I accept"* / counting repeat invitations (3rd, 5th, 7th, 17th).
- **Unverified chatter (`UNVERIFIED`, `1` comment, `08:36:29Z`, `3` likes):** One viewer claimed receiving *"black, gold, Red and now silver"* invitations (unverified; may reference sibling or copycat accounts).
- **Unofficial fan invite (`UNVERIFIED`, `1` comment, `09:06:42Z`, `0` likes):** One viewer posted an unofficial third-party Discord server invite *(invite code omitted; not affiliated with the official gates)*.
- **Media/emoji-only/short replies (`3` empty-text entries, `1` comment with attached image at `05:09:40Z`).**

---

## 8. File Inventory & SHA-256 Checksums

### Committed Artifacts (`Evidence/2026-12-07_transmission-7a-15/`)

All three PNGs are stripped strictly to `[IHDR, IDAT..., IEND]` with validated `zlib.crc32` checksums (`0` `tEXt`/`iTXt`/`zTXt`/`eXIf`/`tIME`/`pHYs`/`sRGB`/`gAMA` chunks). All text files are pure UTF-8 LF (`0` `\r` bytes).

| File | Bytes | SHA-256 | Description |
| --- | --- | --- | --- |
| [t15_b64_averaged.png](t15_b64_averaged.png) | `278,031` | `0a3147791fb4dd208742a9cd4570ad16bbde2597f4a15c9b9606721da522e327` | 184-frame averaged (`23.0–29.1 s`), gamma-boosted 2× upscale (`1728×470`) of `[TRANSMISSION // 7A-15]` from `1080p` |
| [t15_envelope_card.png](t15_envelope_card.png) | `752,977` | `99049c5dea500bed24520fb03b8d1fb7b26c28d43728e0ed9327385435189a69` | Raw watermark-free `1080×1920` frame (`t = 28.0 s`, `f = 840`) showing the `6PM GMT` invitation card and faint `7A-15` text |
| [t15_spectrogram_128k.png](t15_spectrogram_128k.png) | `4,034,495` | `61faa5a721cf36e5e61955458156bc155325e95caec31c80844263ae7a5dddfb` | 4-panel `0–16 kHz` spectrogram audit: full clip, envelope zoom with `8.6 kHz` SBR marker, Era-1 reference, and phase-cancelled residual |
| [t15_metadata_sanitized.json](t15_metadata_sanitized.json) | `10,022` | `4982eedadc1fc076ae75da692795e4b58c05c3facb986bdd95d47f61e0000a58` | Sanitized public metadata, decode parameters, audio metrics, adjacent upload summary, and anonymized comment totals |

### Local Raw Captures (`ignored/swarm-t15/` — Gitignored, Not Committed)

| Local Path *(gitignored)* | Bytes | SHA-256 | Role |
| --- | --- | --- | --- |
| `ignored/swarm-t15/7716420027846544671_1080p.mp4` | `1,255,253` | `53fa89080b660a40c3b1c75b1ca33c92019df409c9b2d11b925439bc9983407b` | Upload 49 `bytevc1_1080p_344613-0` (`1080×1920` HEVC, `64k HE-AACv2`) |
| `ignored/swarm-t15/7716420027846544671_720p_h264.mp4` | `1,728,302` | `822034f7cf2e2deea370a23e360132c75ee7adcbb9edb302423e8dfcfdd482d1` | Upload 49 `h264_720p_474482-0` (`720×1280` H.264, `64k HE-AACv2`) |
| `ignored/swarm-t15/7716420027846544671_download.mp4` | `1,581,989` | `fda51f66970aa616e7f66ab2dc26cd93b65113dc71132824da5dc6ef0bd7ed54` | Upload 49 `download` (`576×1024` H.264 watermarked, `32k HE-AACv2`) |
| `ignored/swarm-t15/7716420027846544671_music.mp3` | `464,651` | `d7cf2d7b70a5cd871d6ac5fb4932a4ce8c4025327d4669c80cdad45a121b7bb6` | Upload 49 `music.playUrl` (`128k MP3`, ID3 `isom`, derived from `64k` MP4) |
| `ignored/swarm-t15/7716420027846544671_meta.json` | `19,388` | `c7f4db9dfaff015f1da85febd60bc24095b74006e021b1e5a4ef3088b43f421c` | Raw `yt-dlp --dump-json` output |
| `ignored/swarm-t15/7716420027846544671_rehydration.json` | `406,583` | `b4e01c7fc5726e1bde65a514d6912991a709351bb08b5ad4ed433ef0b15098fb` | Raw webpage `__UNIVERSAL_DATA_FOR_REHYDRATION__` JSON |
| `ignored/swarm-t15/7716420027846544671_comments_raw.json` | `130,115` | `37a7ec5b3681adae0a33504840a79efd0e00db4bfe8ba679414e1c9134c54c81` | Raw public comments page 1 (`cursor=0`, `29` entries) |
| `ignored/swarm-t15/7716420027846544671_comments_p2_raw.json` | `8,113` | `5d214f4a8192f392af958031ab6b6791ca23cf18764a39b8e820288feb6a0316` | Raw public comments page 2 (`cursor=30`, `2` entries) |
| `ignored/swarm-t15/adj_47_7716303154966498590.mp4` | `4,307,560` | `239fb3c649fab11c05708a39c209d0fd4e59dd254e1f803d3cdb290665010b94` | Upload 47 (`576×1024`) adjacent check (no text, Era 3) |
| `ignored/swarm-t15/adj47_7716303154966498590_music.mp3` | `466,119` | `deb78015c95d78074fd764c8c8ed06affdd61746ada841fa5758fc88bc5213b5` | Upload 47 `music.playUrl` (`128k MP3`, ID3 `qt` / `TEEditor`) |
| `ignored/swarm-t15/adj_48_7716317328329182494.mp4` | `5,238,428` | `d6c7d27e57d9fa7b173ad7034ccdf20991a92cb7832982a282289f0bc19a1ae8` | Upload 48 (`576×1024`) adjacent check (earliest `7A-15`, Era 1) |
| `ignored/swarm-t15/adj48_7716317328329182494_music.mp3` | `467,373` | `c13f9bf19d3265b721809dcce32072f04058d9176360664badaf687383bd7b08` | Upload 48 `music.playUrl` (`128k MP3`, ID3 `qt` / `TEEditor`, zero-SBR) |
| `ignored/swarm-t15/profile_latest.jsonl` | `35,817` | `72c8ce5132fb94a4b480fc7a62462a12b71cd612fd83565f180f74d9df7c6836` | Passive `--flat-playlist --playlist-end 12` `@arcana.aeternum` listing |
