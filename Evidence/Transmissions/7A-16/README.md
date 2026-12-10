# Evidence Drop — `[TRANSMISSION // 7A-16]` Forensic Verification (`2026-12-10`)

> [!IMPORTANT]
> **Status: `VERIFIED` (2026-12-10T14:04–14:16 UTC, passive public OSINT only; 0 CAPTCHAs / 0 login walls bypassed).**
> Local capture `ignored/Transmission-7A-16.mp4` (`3,352,673` B, SHA-256 `722b6451d984af26755d70704a9b7997aa8da7f5c9c0f5a3a7498cbf443c5da6`) is **bit-for-bit identical** to TikTok's live `bytevc1_1080p_918540` stream of `@arcana.aeternum` video [`7717404522032762143`](https://www.tiktok.com/@arcana.aeternum/video/7717404522032762143) (`2026-12-09T20:31:14Z`). It carries a pixel-verified, 48-character single-line Base64 transmission labeled **`[TRANSMISSION // 7A-16]`** decoding via strict round-trip UTF-8 to:
> **`Protocol: Azrael has been invoked.`**
>
> This completes the **`7A-14`..`7A-17` quartet**, mirroring [`7A-14`](../7A-14/README.md)'s 48-character `"Protocol: LUCIFER has been invoked."` syntax.
>
> **Three additional findings (`VERIFIED`):**
> 1. **Six-upload `7A-16` run (`2026-12-08T15:11Z`–`2026-12-09T20:31Z`) & complete Dec 7–10 audit:** Scanning all 14 `@arcana.aeternum` uploads newer than [`7A-15`](../7A-15/README.md) (`7716420027846544671`, `2026-12-07T04:50:59Z`) shows `7A-15` continued for **8 consecutive uploads** through `2026-12-07T23:54:25Z` (`7716714693032725791`), followed by **`[TRANSMISSION // 7A-16]` across 6 consecutive uploads** starting **`2026-12-08T15:11:01Z`** ([`7716950907560283422`](https://www.tiktok.com/@arcana.aeternum/video/7716950907560283422), **`29 h 20 m 13 s` earlier** than `7717404522032762143`; text-box `r = 0.994972–0.995246` across all 6), then **2 clean post-`7A-16` uploads** on Dec 9 `22:50:37Z` (`7717440414684302623`) and Dec 10 `13:22:12Z` (`7717665049883479326`) with no on-screen transmission and unchanged `"JANUARY 1ST, 6PM GMT"` cards. Neither `7A-18` nor a new Spectrogram v3 was observed.
> 2. **Era-1 bare SFX with `12.0 kHz` envelope low-pass brickwall:** The `128 kb/s` zero-SBR `qt` / `TEEditor` MP3 (`music.playUrl`) confirms **Era 1 (bare envelope SFX — zero audio spectrogram v1, v2, or v3)** (`r = 0.964157` vs Era-1 `7A-17`; quiet wing `1.5–5.5 kHz = −100.33 dB/Hz`), while exposing a sharp **`−81 dB` low-pass cliff at `12.0 kHz`** specific to the envelope segment (`19.9–29.23 s`, whereas the opening clip reaches `16.0 kHz`). The same `12.0 kHz` envelope asset appears on the final `7A-15` upload (`7716714693032725791`), earliest `7A-16` (`7716950907560283422`), primary `7A-16` (`7717404522032762143`), and both clean Dec 9–10 uploads.
> 3. **Exact `elst` + LAME audio alignment:** `music.playUrl` (`qt`) lags `1080p.mp4` (`isom`) by `+8,212 samples` (`+0.18621 s`) across both opening and envelope segments — explained to within **`1 sample` (`0.023 ms`)** by the MP4 audio track's `elst` `media_time = 7,106 samples` (`0.16113 s`) plus standard LAME MP3 encoder delay (`1,105 samples` = `0.02506 s`).

- **Account:** `@arcana.aeternum` (`Arcana.Aeternum`, numeric ID `7711064258562081805`, unverified; watermark confirmed on `download` tier)
- **Account bio at capture (`2026-12-10T14:06:44Z`):** `New Order: 1 January` / `No Crypto. No Course. This is not a GAME.` / `Those who remain will do so by choice. Those who enter will do so with intent.` / `The ORDER begins.`
- **Account totals at capture (video-detail `authorStats`):** `23,100` followers, `3` following, `118,900` hearts, `62` videos *(video-detail rounds followers/hearts and omits `friendCount` as `0`, vs exact `23,073` followers, `118,850` hearts, and `friendCount: 3` on profile `statsV2`; up `+13` net from `49` on Dec 7 because 14 new uploads posted while Dec 6 upload `7716303154966498590` is no longer present on the live feed)*
- **Primary URL (local MP4 exact match):** `https://www.tiktok.com/@arcana.aeternum/video/7717404522032762143`
- **Earliest `7A-16` sighting URL:** `https://www.tiktok.com/@arcana.aeternum/video/7716950907560283422` (`2026-12-08T15:11:01Z`)
- **Primary upload timestamp (`createTime`):** `1796848274` → **`2026-12-09T20:31:14Z`**
- **Snowflake timestamp (`7717404522032762143 >> 32`):** `1796848262` → **`2026-12-09T20:31:02Z`** (`12 s` before `createTime`)
- **Exact caption:** `Accept or Regret.` *(`0` hashtags)*
- **Live stats (`2026-12-10T14:06:44Z`, webpage rehydration JSON):** `playCount: 808`, `diggCount: 38`, `commentCount: 10`, `shareCount: 1`, `collectCount: 4`, `repostCount: 0` *(`yt-dlp` & profile listing: `808` views, `38` likes, `10` comments, `1` share/repost)*
- **Opening borrowed clip (`0.000–17.833 s` full, cross-dissolving through `19.867 s`, neutral ID):** 3D animated survival explainer (*"If you find yourself in a room with walls closing in..."*) featuring a character wearing a blue shirt marked `ZACK D. FILMS` and `ZACK D. FILMS` text on a pipe. Treated strictly as an uninvolved third-party source creator (`Zack D. Films`) per [How-The-Investigation-Works.md](../../../How-The-Investigation-Works.md); zero third-party copyrighted frames are committed.

> [!NOTE]
> All raw `.mp4`, `.mp3`, and unsanitized `.json`/`.jsonl` captures remain strictly local inside `ignored/` (excluded via `.gitignore`) to avoid committing third-party footage, signed CDN URLs, or personal identifiers. Only original black-envelope graphics, a derived audio spectrogram plot, and a sanitized public metadata JSON file are committed here.

---

## 1. Chronological Position & Complete `7A-14`..`7A-17` Release Order (`VERIFIED`)

Ordering `@arcana.aeternum`'s audited uploads by UTC timestamp and ByteDance internal `vid:` shard confirms that while `7A-17` was released early (Dec 4), **`7A-15` (Dec 6–7) and `7A-16` (Dec 8–9) ran consecutively back-to-back** in sequential order after the Era 2–3 spectrogram phase, both reverting to Era 1 bare SFX:

| Label / Role | TikTok Video ID | Upload UTC | Internal `vid:` Shard | On-Screen Transmission | Audio Era (`128k MP3` / `.m4v`) |
| --- | --- | --- | --- | --- | --- |
| [`7A-14`](../7A-14/README.md) baseline | *(local `.m4v`)* | Late Nov 2026 | `v15044gf0000dc65jkvog65s6cgul1ng` | `[TRANSMISSION // 7A-14]` | **Era 1:** Bare SFX (`~15.5 kHz`) |
| [`7A-17`](../7A-17/README.md) baseline | [`7715532573555903775`](https://www.tiktok.com/@arcana.aeternum/video/7715532573555903775) | `2026-12-04` | `v15044gf0000dc9gs6nog65vsle1v8m0` | `[TRANSMISSION // 7A-17]` | **Era 1:** Bare SFX (`~15.5 kHz`) |
| `Download` (*HEAR THE WIND*) | [`7715917962963586334`](https://www.tiktok.com/@arcana.aeternum/video/7715917962963586334) | `2026-12-05T20:22:42Z` | `v15044gf0000dca742fog65mpe2lrt50` | None | **Era 2:** Spectrogram v1 (pyramid) |
| `Newest` | [`7716235378859969823`](https://www.tiktok.com/@arcana.aeternum/video/7716235378859969823) | `2026-12-06T16:54:23Z` | `v15044gf0000dcap5ovog65haqe95e0g` | None | **Era 3:** Spectrogram v2 (5-row quote) |
| [`7A-15`](../7A-15/README.md) earliest *(1 of 8)* | [`7716317328329182494`](https://www.tiktok.com/@arcana.aeternum/video/7716317328329182494) | `2026-12-06T22:12:27Z` | `v15044gf0000dcatqtnog65vsl9n18hg` | `[TRANSMISSION // 7A-15]` | **Era 1:** Bare SFX (`~15.5 kHz` `qt`) |
| [`7A-15`](../7A-15/README.md) primary *(2 of 8)* | [`7716420027846544671`](https://www.tiktok.com/@arcana.aeternum/video/7716420027846544671) | `2026-12-07T04:50:59Z` | `v15044gf0000dcb3m9nog65s8fm8kvk0` | `[TRANSMISSION // 7A-15]` | **Era 1:** Bare SFX (`isom` MP3) |
| `7A-15` final *(8 of 8, #09)* | [`7716714693032725791`](https://www.tiktok.com/@arcana.aeternum/video/7716714693032725791) | `2026-12-07T23:54:25Z` | `v15044gf0000dcbke87og65r6qed7uq0` | `[TRANSMISSION // 7A-15]` | **Era 1:** Bare SFX (`12.0 kHz` LP `qt`) |
| **`7A-16` earliest *(1 of 6, #08)*** | [`7716950907560283422`](https://www.tiktok.com/@arcana.aeternum/video/7716950907560283422) | **`2026-12-08T15:11:01Z`** | **`v15044gf0000dcc1qcvog65rovftk350`** | **`[TRANSMISSION // 7A-16]`** | **Era 1:** Bare SFX (`12.0 kHz` LP `qt`) |
| **`7A-16` primary *(6 of 6, #03)*** | [`7717404522032762143`](https://www.tiktok.com/@arcana.aeternum/video/7717404522032762143) | **`2026-12-09T20:31:14Z`** | **`v15044gf0000dccrjunog65lh56oilp0`** | **`[TRANSMISSION // 7A-16]`** | **Era 1:** Bare SFX (`12.0 kHz` LP `qt`) |
| Post-`7A-16` clean (#02) | [`7717440414684302623`](https://www.tiktok.com/@arcana.aeternum/video/7717440414684302623) | `2026-12-09T22:50:37Z` | `v15044gf0000dcctm87og65helfq3oe0` | **None** (`max 2.45/255`) | **Era 1:** Bare SFX (`12.0 kHz` LP `qt`) |
| Post-`7A-16` clean (#01) | [`7717665049883479326`](https://www.tiktok.com/@arcana.aeternum/video/7717665049883479326) | `2026-12-10T13:22:12Z` | `v15044gf0000dcdaelnog65ptvpg8f1g` | **None** (`max 2.21/255`) | **Era 1:** Bare SFX (`12.0 kHz` LP `qt`) |

*Lexicographic `vid:` progression:* `dc65jk` (`7A-14`) < `dc9gs6` (`7A-17`) < `dca742` (Era 2) < `dcap5o` (Era 3) < `dcatqt` (`7A-15` #1) < `dcb3m9` (`7A-15` #2) < `dcbke8` (`7A-15` #8) < **`dcc1qc` (`7A-16` #1)** < **`dccrju` (`7A-16` #6)** < `dcctm8` (clean Dec 9) < `dcdael` (clean Dec 10).

---

## 2. Container, Stream & ID3 Provenance Audit (`VERIFIED`)

The user-provided local file `ignored/Transmission-7A-16.mp4` (`3,352,673` B, SHA-256 `722b6451d984af26755d70704a9b7997aa8da7f5c9c0f5a3a7498cbf443c5da6`, MD5 `62cf94c5ce3993961cc5327a949b7c4b`) is **byte-for-byte identical** to TikTok's live `bytevc1_1080p_918540-0` stream of `7717404522032762143`.

All three MP4 tiers share identical `moov`/`udta`/`meta` tags (`major_brand=isom`, `minor_version=512`, `aigc_info={"aigc_label_type":0}`, `comment=vid:v15044gf0000dccrjunog65lh56oilp0`, `vid_md5=9bf6d6ee3afc34221d1b178e3f24145a`, `encoder=Lavf58.76.100`, container `creation_time=0` / unset), exactly **`2` `trak` boxes (`1 vmhd`, `1 smhd`)**, **`876` decoded video frames at `30.000 fps` (`29.200 s` exact)**, `1,280,124` decoded stereo audio samples (`29.0278 s` at `44,100 Hz`), and **`0` trailing bytes**. `yt-dlp` also listed `bytevc1_540p_470555-{0,1}` (`576×1024`, `1,717,528` B) and `bytevc1_720p_590392-{0,1}` (`720×1280`, `2,154,932` B) alongside mirrored `-1` CDN endpoints.

| Tier / Format ID | Top-Level MP4 Boxes (Bytes) | Video Stream | Audio Stream (`esds` `avgBitrate` / `ASC`) | Bytes | Trailing |
| --- | --- | --- | --- | --- | --- |
| `bytevc1_1080p_918540-0` *(matches local MP4)* | `ftyp` `28`, `moov` `25,805`, `free` `8`, `mdat` `3,326,832` | HEVC Main (`hvc1`), `1080×1920`, `30 fps`, `847 kb/s` | `HE-AACv2`, `44.1 kHz` stereo, `64 kb/s` (`64,006` / `eb8a0800`) | `3,352,673` | `0` |
| `h264_720p_1269716-0` | `ftyp` `32`, `moov` `25,231`, `free` `8`, `mdat` `4,609,193` | H.264 High (`avc1`), `720×1280`, `30 fps`, `1,198 kb/s` | `HE-AACv2`, `44.1 kHz` stereo, `64 kb/s` (`64,006` / `eb8a0800`) | `4,634,464` | `0` |
| `download` *(watermarked)* | `ftyp` `32`, `moov` `25,312`, `free` `8`, `mdat` `4,325,143` | H.264 High (`avc1`), `576×1024`, `30 fps`, `1,152 kb/s` | `HE-AACv2`, `44.1 kHz` stereo, `32 kb/s` (`32,032` / `eb8a0800`) | `4,350,495` | `0` |
| `music.playUrl` *(`original sound`)* | ID3v2.4.0 (`503` B; audio offset `513`; no ID3v1) | *(audio only)* | MP3 `44.1 kHz` stereo, `128 kb/s`, `29.231 s` (`1,289,088` samp) | `468,209` | `0` *(no `TAG`)* |

### `music.playUrl` Direct `qt` / `TEEditor` Provenance & `elst` Alignment (`VERIFIED`)

Unlike `7A-15` upload 49's delayed `isom` re-encode, **`7717404522032762143_music.mp3` is a clean direct QuickTime / `TEEditor` zero-SBR transcode**, matching the standard `@arcana.aeternum` creator pipeline:

```text
ID3v2.4.0 (503 bytes; audio begins at byte 513; has ID3v1: False)
  TXXX major_brand                   = qt  
  TXXX minor_version                 = 512
  TXXX compatible_brands             = qt  
  TXXX Hw                            = 1
  TXXX bitrate                       = 6912000
  TXXX com.apple.quicktime.copyright = 6e5f7690e938c20f0323295942b81acd
  TXXX com.apple.quicktime.software  = {"publicMode":"1","TEEditor":"2","isFastImport":"1","alpha_split_type":"0","transType":"0","te_is_reencode":"0","source":"5"}
  TXXX maxrate                       = 0
  TXXX source                        = 5
  TXXX te_is_reencode                = 0
  TXXX writerType                    = -1
  TSSE                               = Lavf58.28.101
```

- **Prompt `music.id` minting:** `music.id = 7717404543700552462` (`snowflake = 1796848267` → **`2026-12-09T20:31:07Z`**), minted **`7 s` before `createTime` (`20:31:14Z`)** — consistent with adjacent direct `qt` uploads (`−5 s` on earliest `7A-16` #08, `−2 s` on Dec 9 #02, `−4 s` on Dec 10 #01).
- **Sample-identical MP4 audio & `elst` offset proof:** `1080p.mp4` and `720p_h264.mp4` decode to **sample-identical audio** (`1,280,124` samples, `max_abs_diff = 0.0`). `music.mp3` lags `1080p.mp4` by **`+8,212 samples` (`+0.18621 s`)** uniformly across both the opening (`2–10 s`, `r = 0.965855`) and envelope (`20–28 s`, `r = 0.941229`). Inspecting `1080p.mp4`'s audio track `elst` box (offset `256`) reveals `media_time = 7,106 samples` (`0.16113 s`); adding standard LAME MP3 encoder delay (`1,105 samples` = `0.02506 s`) yields **`8,211 samples` (`0.18619 s`)**, matching the measured lag within `1 sample` (`0.023 ms`).

---

## 3. Pixel-by-Pixel Audit & Decode of `[TRANSMISSION // 7A-16]` (`VERIFIED`)

![](t16_b64_averaged.png)

*186-frame average (`f = 690–875`, `23.000–29.167 s`) from `ignored/Transmission-7A-16.mp4` (`1080×1920`), crop `x = 108..972, y = 1485..1720` (`864×235`), neutral grayscale normalization (`p25 = 0.69`, `max_luma = 46.33 / 255`, `max_rgb = 49.19`, `gamma = 0.58`), 2× Lanczos upscale (`1728×470`).*

### Timeline & Render Properties (`1080×1920`, `30.000 fps`)

- **Opening clip & smooth cross-dissolve (`0.000–19.867 s`):** Unlike `7A-15`'s hard frame cut, the closing-walls animation transitions into the sealed black envelope via a **2-second cross-dissolve** across **`f = 535–596` (`17.833–19.867 s`)**: top-left corner luma falls monotonically from `75.27` (`f = 535`) to `0.01` (`f = 596`), while center-region correlation against the closed envelope (`f = 600`) climbs from `+0.1660` (`f = 535`) to `+0.9152` (`f = 596`) and `+0.9964` (`f = 599`).
- **Chromatic-glitch text entry:** Red/white vertical glitch smear enters the lower text box at **`f = 600` (`20.000 s`, `R − B` rises `0 → 6`, peak luma `40 → 53`)**, peaking at **`R − B = 71 / 255`** at `f = 616` (`20.533 s`). Between **`f = 613–618` (`20.433–20.600 s`)**, the detached **black wax seal falls directly across the text area** (specular white highlight reaching `255`), after which the red channel offset drops cleanly to `R − B = 12` at `f = 631` (`21.033 s`) and `≤ 8` by `22.667 s`.
- **Steady-state display:** `21.033–29.200 s` (`f = 631–875`), low-opacity left-aligned (`x = 164`) bold geometric sans-serif gray text over near-black background (`bg_med = 0.91 / 255`, steady-state `f = 690–875` averaged peak luma **`46.33 / 255`**, `~18.2%` intensity). No mid-video or secondary appearance occurs in `0.0–17.8 s`.

### Exact Transcribed Block (Verbatim, with Blank-Line Spacing)

Row bounding boxes (`>8` luma in `f = 690–875` averaged `1080p`): header `y = 1539..1563` (`h = 25`, `x = 164..475`, `max = 46.33`), blank gap `29 px`, Base64 body `y = 1593..1617` (`h = 25`, `x = 165..915`, `max = 45.58`), blank gap `28 px`, footer `y = 1646..1666` (`h = 21`, `x = 163..488`, `max = 45.36`).

```text
[TRANSMISSION // 7A-16]

UHJvdG9jb2w6IEF6cmFlbCBoYXMgYmVlbiBpbnZva2VkLg==

// END OF TRANSMISSION
```

### Deterministic Base64 Verification & Vertical-Bar (`I`/`l`) Uniqueness Check

- **Length & structure:** Single line of **`48` Base64 characters** (12 quartets, terminated with `==` padding).
- **Strict decode (`base64.b64decode(raw, validate=True)`):** **`34` UTF-8 bytes** (`base64.b64encode` re-encodes back to the exact 48-character string: **`True`**).
- **Full decoded UTF-8 plaintext:**
  > **`Protocol: Azrael has been invoked.`**
- **Actionable external indicator check:** Contains **zero** URLs, domains, handles, Telegram channels/bots, dates, or wallet/token addresses. Introduces the new campaign proper noun **`Azrael`** (`Protocol: Azrael`, title-case, paralleling `7A-14`'s all-caps `Protocol: LUCIFER`).
- **`I` vs `l` geometric sans-serif ambiguity (`3` positions):** As in `7A-14` and `7A-15`, uppercase `I` and lowercase `l` render as visually indistinguishable straight vertical bars (`0`-indexed positions `[12, 19, 31]`). Exhaustively evaluating all `2^3 = 8` `{I, l}` permutations:
  - Position **`12`** (`Q04` `IEF6` → `' Az'`) is **mathematically forced to `I`** (`l` yields invalid non-UTF-8 byte `0x94`: `b'Protocol:\x94Az...'`).
  - Only `4 / 8` permutations are all-printable ASCII (`AzraHl` / `beHn` corruptions for `III`, `IIl`, `IlI`), leaving **exactly one** valid English string (`Ill` → **`Protocol: Azrael has been invoked.`**).
  - Visually, numeral `1` in this typeface carries a distinct top-left flag/hook (see `7A-16` in the header); even expanding exhaustively to all `3^3 = 27` `{I, l, 1}` combinations produces only non-word corruptions (`Azraul`, `beun`), leaving **`Protocol: Azrael has been invoked.`** strictly unique. No uppercase `O` or digit `0` appears in the Base64 string (only lowercase `o` at index `23`, `bCBo` → `'l h'`).

### Complete Layout Evolution Across the `7A-14`..`7A-17` Quartet (`VERIFIED`)

| Transmission | Earliest Audited `vid:` (UTC) | Alignment | Header | Base64 Structure | Footer | Blank Lines | Decoded Plaintext |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [`7A-14`](../7A-14/README.md) | `dc65jk` *(late Nov)* | **Center** | `[TRANSMISSION // 7A-14]` | 1 line (`48` chars) | `// END OF TRANSMISSION` | No | `Protocol: LUCIFER has been invoked.` |
| [`7A-17`](../7A-17/README.md) | `dc9gs6` *(Dec 4)* | **Left** | `[TRANSMISSION // 7A-17]` | 3 independent lines (`44`, `64`, `40`) | Base64 `Status: TRANSMISSION COMPLETE` | No | `Payload-1: Question everything.` / `Payload-2: The truth begins where reality ends.` |
| [`7A-15`](../7A-15/README.md) | `dcatqt` *(Dec 6 `22:12Z`, 8 uploads)* | **Left** | `[TRANSMISSION // 7A-15]` | 1 wrapped string (`32+32+56 = 120`) | `// END OF TRANSMISSION` | **Yes** | `They do not want you to discover the Gate, for beyond it lies the spark of a revolution.` |
| **`7A-16`** | **`dcc1qc` *(Dec 8 `15:11Z`, 6 uploads)*** | **Left** | `[TRANSMISSION // 7A-16]` | **1 line (`48` chars)** | `// END OF TRANSMISSION` | **Yes** | **`Protocol: Azrael has been invoked.`** |

---

## 4. Invitation Card, Masked-Figure Overlay & Secondary Visual Layers (`VERIFIED`)

![](t16_envelope_card.png)

*Raw watermark-free `1080×1920` frame from `ignored/Transmission-7A-16.mp4` at `t = 28.000 s` (`f = 840`), original black-envelope segment only.*

- **Invitation card (`24.0–29.200 s`):** Uses the unchanged typewriter template and verbatim date **`"JANUARY 1ST, 6PM GMT"`**:
  ```text
  THIS IS YOUR OFFICIAL INVITATION
  JANUARY 1ST, 6PM GMT
  —
  FEW ARE CALLED TO SEEK.
  FEWER STILL SHALL ENTER.
  ```
- **Gold-masked figure overlay (`0.0–19.6 s`): ABSENT.** High-pass template cross-correlation against `Transmission-7A-17.m4v`'s `t = 7.0 s` seated gold-masked portrait across every 10th frame (`f = 0..590`) peaks at **`|r| = 0.0352`** (`+0.0352` at `f = 170`, `5.67 s` — pure noise; `3.0–9.0 s` window stays within `−0.0229` to `+0.0352`). Visual contact-sheet inspection of `0–19 s` confirms no overlaid figure at any timestamp.
- **QR outro card: ABSENT.** The clip ends on the open black envelope (`f = 875`, `29.200 s`). `cv2.QRCodeDetector` scanned every 15th frame across the full video plus every single frame of the final `2.2 s` (`f = 810–875`) and returned **`0` decoded QR payloads** (`9` empty-decode geometric false-positive quads from room tiles/envelope texture).
- **Margin & subliminal scan: NEGATIVE.** All `|jump| > 5.0` luma events in `0–17.5 s` correspond solely to normal scene cuts and camera motion within the opening animation (e.g., corridor fade at `0.4–1.4 s`, character close-up cut at `9.5 s`, panel close-up at `14.6 s`). Averaging `f = 720–875` (`24.0–29.2 s`) confirms zero additional text below `7A-16` (`y = 1700..1920`, `max = 1.48 / 255`, `mean = 0.31`), left margin (`x < 135`, `max = 0.92`), or right margin (`x > 950`, `max = 1.44`); `y = 0..450` (`max = 106.23`) contains only the smooth overhead spotlight cone.

---

## 5. Audio Spectrogram, Phase Cancellation & Era Classification (`VERIFIED`)

![](t16_spectrogram_128k.png)

- **Stereo-to-mono splice:** Opening borrowed narration is stereo (`L − R` RMS `0.0378–0.0990` during `0–19.6 s` in `music.mp3`), switching cleanly to **exact pure mono (`L − R` RMS `0.000000`)** at **`19.7 s`** (`1080p.mp4`) / **`19.9 s`** (`music.mp3`, offset by the `+0.186 s` `elst` + LAME delay).
- **Audio tail (no QR silence):** Unlike `7A-17`'s `6.2 s` all-zero QR tail, `7717404522032762143` terminates inside the active ambient bed (`music.mp3` last `0.5 s`: `rms = 0.037272`, `max_abs = 0.143060`; last `0.1 s`: `rms = 0.052089`, `max_abs = 0.143060`; `1080p.mp4` last `0.5 s`: `rms = 0.037528`, `max_abs = 0.125789`).
- **Cross-correlation classification (`20.0–28.5 s`, `44,100 Hz` mono `0.5·(L+R)`):**
  - `7A-16` (`7717404522032762143_music.mp3`, `128k qt`) vs **Era-1 `7A-15` upload 48 (`128k qt`)**: **`r = +0.967962`** (`ref_t − t16_t = −0.03383 s`).
  - `7A-16` (`128k qt`) vs **Era-1 `7A-17` (`128k qt`)**: **`r = +0.964157`** (`ref_t − t16_t = +1.02984 s`; vs `Cruise-Ship` `128k qt`: `+0.961908`; vs local `7A-17.m4v`: `+0.918236`; vs `7A-14.m4v`: `+0.916048`).
  - `7A-16` (`128k qt`) vs **Era-2 `01:08Z` (`128k qt`)**: `r = +0.827795` (vs `Download.m4v`: `+0.793232`).
  - `7A-16` (`128k qt`) vs **Era-3 upload 47 (`128k qt`)**: `r = +0.771522` (vs `Newest.m4v`: `+0.738745`; vs `Dog1.m4v`: `+0.739956`).

### Band-by-Band Waveform Correlation, Coherence & Phase Cancellation (`20.2–28.2 s`)

| Band (Hz) | `wf_r` (MP3 vs `1080p`) | `wf_r` (MP3 vs Era-1 `7A-17`) | `spec_r` (vs Era-1) | Mean `\|coh\|` (vs Era-1) | Phase-Cancel Atten. (Paper Slide)\* | `7A-16 − Era-1` Median PSD |
| --- | --- | --- | --- | --- | --- | --- |
| `100 – 1,500` | `+0.9967` | **`+0.9923`** | `+0.9788` | `0.9904` | **`−17.43 dB`** | `+0.02 dB` |
| `1,500 – 5,500` | `+0.9597` | **`+0.9490`** | `+0.9621` | `0.9487` | **`−9.73 dB`** | `−0.08 dB` |
| `5,500 – 8,000` | `+0.8812` | **`+0.8796`** | `+0.9435` | `0.8926` | **`−7.06 dB`** | `+0.11 dB` |
| `8,000 – 8,600` | `+0.8131` | **`+0.8701`** | `+0.9396` | `0.8888` | **`−7.03 dB`** | `+0.18 dB` |
| `8,600 – 10,000` | `+0.0334` *(MP4 SBR)* | **`+0.8293`** *(zero-SBR!)* | `+0.9281` | **`0.8619`** | **`−5.99 dB`** | `+0.41 dB` |
| `10,000 – 11,800` | `−0.0013` *(MP4 SBR)* | **`+0.7727`** *(zero-SBR!)* | `+0.8764` | **`0.7990`** | **`−4.90 dB`** | `+0.01 dB` |
| `11,800 – 14,000` | `−0.0343` | `+0.2106` *(LP wall)* | `+0.4595` | `0.1543` | `−1.54 dB` | **`−77.46 dB`** |

*\* Measured across the `23.4–26.2 s` paper slide via `Z − H(f)·Z_Era1`. Scalar time-domain subtraction (`alpha = 0.9418, r = 0.950046`) reduces paper-slide RMS from `0.05444` to `0.01696` (`−10.13 dB`). Notice the decisive zero-SBR proof: above `8.6 kHz`, `music.mp3` drops to `wf_r ≈ 0` against `1080p.mp4` (whose `64k HE-AACv2` synthesizes SBR above `8.6 kHz`) while staying tightly phase-locked (`wf_r = +0.8293`, `|coh| = 0.8619`) with Era-1 `7A-17`'s zero-SBR `qt` MP3 all the way to `11.8 kHz`.*

### Source-Asset `12.0 kHz` Low-Pass Cliff (`VERIFIED`)

Within the **exact same `7717404522032762143_music.mp3` file**, the opening narration (`5–15 s`) carries full bandwidth through `15.5 kHz` (`12.5–15.5 kHz = −69.3 to −76.1 dB/Hz`), whereas the spliced envelope paper slide (`23.4–26.2 s`) plunges by **`−81.1 dB`** across `11.5–13.0 kHz`: `11.0–11.5 kHz = −75.82 dB/Hz` → `11.5–12.0 kHz = −81.64 dB/Hz` → `12.0–12.5 kHz = −103.78 dB/Hz` → `12.5–13.0 kHz = −156.93 dB/Hz` (vs Era-1 `7A-17`'s `−78.58 dB/Hz`). Because `music.mp3` itself encodes up to `16.0 kHz` during `0–19.8 s`, the `12.0 kHz` brickwall originates inside the **creator's pre-exported envelope asset** (consistent with a `24 kHz`-resampled clip imported into `TEEditor`).

### Apples-to-Apples Quiet Right-Wing Welch PSD (`1.0 s` Window, `0.5·(L+R)`, `nperseg = 2048`, `dB/Hz`)

| Clip / Stream | Aligned Window (s) | `1.5–5.5 kHz` Mean (Max) | `5.5–11.5 kHz` Mean | `11.5–15.5 kHz` Mean | Paper Slide `12.5–15 kHz` | Classification |
| --- | --- | --- | --- | --- | --- | --- |
| **`7A-16` #03 primary `music.mp3` (`128k qt`)** | `26.61–27.61` | **`−100.33`** (`−92.61`) | **`−102.09`** | **`−169.41`** | `−165.61` | **Era 1 (Bare SFX, `12 kHz` LP)** |
| **`7A-16` #03 `1080p.mp4` (`64k HE-AACv2`)** | `26.42–27.42` | **`−100.09`** (`−92.11`) | **`−102.22`** | `−131.19` | `−131.39` | **Era 1 (Bare SFX, `12 kHz` LP)** |
| **`7A-16` #03 `download.mp4` (`32k HE-AACv2`)** | `26.42–27.42` | **`−99.56`** (`−91.58`) | **`−103.08`** | `−130.52` | `−124.20` | **Era 1 (Bare SFX, `12 kHz` LP)** |
| **`7A-16` #08 earliest `music.mp3` (`128k qt`)** | `26.39–27.39` | **`−100.35`** (`−92.55`) | **`−102.05`** | **`−167.22`** | `−167.10` | **Era 1 (Bare SFX, `12 kHz` LP)** |
| `7A-15` #09 final `music.mp3` (`128k qt`) | `26.39–27.39` | **`−100.35`** (`−92.57`) | **`−102.05`** | **`−168.91`** | `−167.13` | Era 1 (Bare SFX, `12 kHz` LP) |
| Clean #02 Dec 9 `22:50Z` `music.mp3` (`128k qt`) | `26.61–27.61` | **`−100.33`** (`−92.61`) | **`−102.09`** | **`−169.41`** | `−165.61` | Era 1 (Bare SFX, `12 kHz` LP) |
| Clean #01 Dec 10 `13:22Z` `music.mp3` (`128k qt`) | `26.61–27.61` | **`−100.33`** (`−92.61`) | **`−102.09`** | **`−169.41`** | `−165.61` | Era 1 (Bare SFX, `12 kHz` LP) |
| Era-1 `7A-17` `music.mp3` (`128k qt`) | `27.64–28.64` | `−100.09` (`−92.31`) | `−101.89` | `−103.62` | `−80.42` | Era 1 (Bare SFX, `15.5 kHz`) |
| Era-2 `01:08Z` `music.mp3` (`128k qt`) | `26.99–27.99` | **`−71.53`** (`−60.20`) | `−92.74` | `−103.53` | *(Spec v1)* | Era 2 (Spec v1 pyramid) |
| Era-3 `Newest` `music.mp3` (`128k qt`) | `26.99–27.99` | **`−79.32`** (`−64.39`) | **`−80.83`** | `−104.94` | *(Spec v2)* | Era 3 (Spec v2 5-row quote) |

*No Spectrogram v1, v2, or v3 exists anywhere across `0.0–29.23 s` on `7A-16` or on either subsequent Dec 9–10 clean upload.*

---

## 6. Complete Dec 7–10 `@arcana.aeternum` Sweep (`14` New Uploads Audited; `VERIFIED`)

A passive `--flat-playlist --playlist-end 25` listing of `@arcana.aeternum` identified exactly **14 uploads newer than `7716420027846544671`** (Dec 7 `04:50:59Z`). Every single upload was downloaded (`576×1024` tier, plus `128k qt MP3` on boundary uploads #01, #02, #03, #08, #09), averaged over its final 3–4 seconds for bottom-margin text, and cross-correlated against Era 1–3 audio baselines:

| Rank | TikTok Video ID | Upload UTC | Internal `vid:` Shard | Caption | Frames | Bottom Max Luma | On-Screen Transmission | Audio Era |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #01 | [`7717665049883479326`](https://www.tiktok.com/@arcana.aeternum/video/7717665049883479326) | `2026-12-10T13:22:12Z` | `dcdael` | `Accept or Regret.` | `876` | `2.21` | **None** *(card `"JANUARY 1ST, 6PM GMT"`)* | Era 1 (`12k` LP `qt`) |
| #02 | [`7717440414684302623`](https://www.tiktok.com/@arcana.aeternum/video/7717440414684302623) | `2026-12-09T22:50:37Z` | `dcctm8` | `Its now or never. Do not get left behind.` | `876` | `2.45` | **None** *(card `"JANUARY 1ST, 6PM GMT"`)* | Era 1 (`12k` LP `qt`) |
| **#03** | [`7717404522032762143`](https://www.tiktok.com/@arcana.aeternum/video/7717404522032762143) | **`2026-12-09T20:31:14Z`** | **`dccrju`** | `Accept or Regret.` | `876` | **`46.33`** | **`[TRANSMISSION // 7A-16]` *(6 of 6; local MP4)*** | Era 1 (`12k` LP `qt`) |
| **#04** | [`7717385486313999646`](https://www.tiktok.com/@arcana.aeternum/video/7717385486313999646) | `2026-12-09T19:17:22Z` | `dccqi8` | `Accept or Regret.` | `876` | `50.62` | **`[TRANSMISSION // 7A-16]`** (`r = 0.995116`) | Era 1 (Bare SFX) |
| **#05** | [`7717338514794351902`](https://www.tiktok.com/@arcana.aeternum/video/7717338514794351902) | `2026-12-09T16:15:09Z` | `dccnss` | `Accept or get left behind.` | `879` | `49.52` | **`[TRANSMISSION // 7A-16]`** (`r = 0.995246`) | Era 1 (Bare SFX) |
| **#06** | [`7717189405349350686`](https://www.tiktok.com/@arcana.aeternum/video/7717189405349350686) | `2026-12-09T06:36:30Z` | `dccfdk` | `Accept or Regret.` | `892` | `50.62` | **`[TRANSMISSION // 7A-16]`** (`r = 0.995150`) | Era 1 (Bare SFX) |
| **#07** | [`7717025655593962765`](https://www.tiktok.com/@arcana.aeternum/video/7717025655593962765) | `2026-12-08T20:01:02Z` | `dcc63d` | `Accept or Regret. ` | `892` | `50.58` | **`[TRANSMISSION // 7A-16]`** (`r = 0.995146`) | Era 1 (Bare SFX) |
| **#08** | [`7716950907560283422`](https://www.tiktok.com/@arcana.aeternum/video/7716950907560283422) | **`2026-12-08T15:11:01Z`** | **`dcc1qc`** | `Accept or regret. Follow and check highlight to join and accept.` | `869` | `49.85` | **`[TRANSMISSION // 7A-16]` *(1 of 6; earliest)*** (`r = 0.994972`) | Era 1 (`12k` LP `qt`) |
| #09 | [`7716714693032725791`](https://www.tiktok.com/@arcana.aeternum/video/7716714693032725791) | `2026-12-07T23:54:25Z` | `dcbke8` | `Accept or Regret.` | `869` | `49.08` | `[TRANSMISSION // 7A-15]` *(8 of 8; final)* | Era 1 (`12k` LP `qt`) |
| #10 | [`7716674889645640974`](https://www.tiktok.com/@arcana.aeternum/video/7716674889645640974) | `2026-12-07T21:20:12Z` | `dcbi5g` *(v12044gd)* | `Accept or Regret.` | `784` | `48.48` | `[TRANSMISSION // 7A-15]` *(7 of 8)* | Era 1 (Bare SFX) |
| #11 | [`7716655672699424014`](https://www.tiktok.com/@arcana.aeternum/video/7716655672699424014) | `2026-12-07T20:05:27Z` | `dcbh2m` | `Accept or Regret.` | `835` | `50.40` | `[TRANSMISSION // 7A-15]` *(6 of 8)* | Era 1 (Bare SFX) |
| #12 | [`7716624047869578527`](https://www.tiktok.com/@arcana.aeternum/video/7716624047869578527) | `2026-12-07T18:02:57Z` | `dcbf91` | `Accept or Regret.` | `874` | `47.78` | `[TRANSMISSION // 7A-15]` *(5 of 8)* | Era 1 (Bare SFX) |
| #13 | [`7716593357782306079`](https://www.tiktok.com/@arcana.aeternum/video/7716593357782306079) | `2026-12-07T16:03:43Z` | `dcbdh9` | `Accept or Regret.` | `874` | `47.59` | `[TRANSMISSION // 7A-15]` *(4 of 8)* | Era 1 (Bare SFX) |
| #14 | [`7716548426166521119`](https://www.tiktok.com/@arcana.aeternum/video/7716548426166521119) | `2026-12-07T13:09:26Z` | `dcbatj` | `Accept or Regret.` | `874` | `47.95` | `[TRANSMISSION // 7A-15]` *(3 of 8)* | Era 1 (Bare SFX) |

*Every one of the 6 `7A-16` uploads pairs the identical `[TRANSMISSION // 7A-16]` outro template (`text_r = 0.994972–0.995246`, `text_MAD = 0.409–0.425 / 255`) with a distinct opening clip (`f = 100` `MAD = 51.48–97.51`).*

---

## 7. Anonymized Public Comment Scan (`COMMUNITY-REPORTED` Context; `0` Handles Committed)

Passive retrieval of public comments on `7717404522032762143` at `2026-12-10T14:08Z` returned **`8` top-level comments** (`total = 8`, `has_more = 0`; video counter reported `10` including `2` replies or removed comments; **`0` creator comments, pins, or creator likes**). All commenter usernames, IDs, and invite links are omitted:

- **Independent community recognition (`1` comment, `2026-12-09T20:46:09Z`, `14 m 55 s` after upload, `0` likes):** Commented `"Azrael huh?"` — independently corroborating the decoded `Azrael` keyword shortly after upload.
- **Invitation time-change question (`1` comment, `2026-12-09T21:46:12Z`, `0` likes):** Asked why the card time changed from `"8pm gmt"` to `"6pm gmt"`.
- **General audience reaction (`5` comments, `2026-12-09T20:35Z`–`2026-12-10T03:46Z`, `0` likes):** Standard acceptance replies (`"i accept"`, `"I accept"`, `"accept"`, `"I’m in"`, `"3oth invite"`).
- **Unofficial third-party Discord invite (`UNVERIFIED`, `1` comment, `2026-12-09T22:40:24Z`, `1` like):** One viewer promoted an unofficial third-party Discord server *(invite code redacted/omitted; not affiliated with the official gates)*.

---

## 8. File Inventory & SHA-256 Checksums

### Committed Artifacts (`Evidence/Transmissions/7A-16/`)

All three PNGs are stripped strictly to `[IHDR, IDAT..., IEND]` with validated `zlib.crc32` checksums (`0` `tEXt`/`iTXt`/`zTXt`/`eXIf`/`tIME`/`pHYs`/`sRGB`/`gAMA` chunks and `0` trailing bytes). All text files are pure UTF-8 LF (`0` `\r` bytes).

| File | Bytes | SHA-256 | Description |
| --- | --- | --- | --- |
| [t16_b64_averaged.png](t16_b64_averaged.png) | `525,330` | `867e18631056e0c9590a23ae0fd039db959a9a07d0a2c5c585e96b095d1e6eb1` | 186-frame averaged (`23.0–29.2 s`), gamma-boosted 2× upscale (`1728×470`) of `[TRANSMISSION // 7A-16]` from `1080p` |
| [t16_envelope_card.png](t16_envelope_card.png) | `1,067,046` | `eaeeebfef3c7129333217203cbecbade084fcebcda309006f829d0c1239e8635` | Raw watermark-free `1080×1920` frame (`t = 28.0 s`, `f = 840`) showing the `"JANUARY 1ST, 6PM GMT"` invitation card and faint `7A-16` text |
| [t16_spectrogram_128k.png](t16_spectrogram_128k.png) | `6,107,381` | `a1680ef7f8ed99855bdbad9850dcda412bd674a96352abb2d72c9702e9b7b288` | 4-panel `0–16 kHz` spectrogram audit: full `128k qt MP3`, envelope zoom with `12.0 kHz` low-pass & `8.6 kHz` SBR markers, Era-1 reference, and phase-cancelled residual |
| [t16_metadata_sanitized.json](t16_metadata_sanitized.json) | `19,527` | `084549652f45f2003f79b3eb63ef06b72ce7be149c63e0e2290df1dfd8fd3c5d` | Sanitized public metadata, Base64 decode & `I`/`l` uniqueness parameters, audio metrics, complete Dec 7–10 14-upload sweep, and anonymized comment summary |

### Local Raw Captures (Gitignored Local Capture Archive under `ignored/`, Not Committed)

| Local Filename *(gitignored under `ignored/`)* | Bytes | SHA-256 | Role |
| --- | --- | --- | --- |
| `ignored/Transmission-7A-16.mp4` | `3,352,673` | `722b6451d984af26755d70704a9b7997aa8da7f5c9c0f5a3a7498cbf443c5da6` | Primary user-provided local MP4 (`1080×1920` HEVC, `64k HE-AACv2`; bit-for-bit identical to live `bytevc1_1080p_918540-0`) |
| `7717404522032762143_1080p.mp4` | `3,352,673` | `722b6451d984af26755d70704a9b7997aa8da7f5c9c0f5a3a7498cbf443c5da6` | Live `bytevc1_1080p_918540-0` download confirming exact SHA-256 identity with `ignored/Transmission-7A-16.mp4` |
| `7717404522032762143_720p_h264.mp4` | `4,634,464` | `0ae0a246d9ec39fd0142568bb3573eb5d327e4287f5d7ff8625f407a5719eea9` | Live `h264_720p_1269716-0` (`720×1280` H.264, `64k HE-AACv2`, sample-identical audio to `1080p`) |
| `7717404522032762143_download.mp4` | `4,350,495` | `afe0b3e701de4550fe970c68b910a06fc8dda978c46f537547aa5ecf1aeabc18` | Live `download` tier (`576×1024` H.264 watermarked, `32k HE-AACv2`) |
| `7717404522032762143_music.mp3` | `468,209` | `c3cd22fa13be9f8b3b9f2424a9aba8bfc7a57ade266e27c30828af7a036af3af` | Live `music.playUrl` (`128k MP3`, direct zero-SBR `qt` / `TEEditor`, `12.0 kHz` envelope LP) |
| `7717404522032762143_meta.json` | `19,279` | `13f7ac85c23c5d9e9f6de007d8d20d791aaec972b47ef0e62e0b953ae00201ff` | Raw `yt-dlp --dump-json` metadata for `7717404522032762143` |
| `7717404522032762143_rehydration.json` | `415,079` | `4566e482c0bf5648270da8247e396f63a2360c0c1f9518634ddc9f3a78f59546` | Raw webpage `__UNIVERSAL_DATA_FOR_REHYDRATION__` JSON for `7717404522032762143` |
| `7717404522032762143_comments_raw.json` | `26,346` | `0997e070abd4da4869e09c97ca51dbc790ce66754e0bac818786954462df9f8e` | Raw public comments API payload (`8` top-level entries, `has_more = 0`) |
| `profile_latest.jsonl` | `73,969` | `8279e4e95db66c4ecbe1ead8f9de2a7b9bb12a3e9fca6d408f54f506ae302f83` | Passive `--flat-playlist --playlist-end 25` `@arcana.aeternum` listing (`2026-12-10T14:05Z`) |
| `adj_01_7717665049883479326.mp4` | `2,588,707` | `6f2d0714f7111aa0637598843f51552fe67c85dd58a1e3b05563e61e12fa0151` | Dec 10 `13:22Z` #01 check (`576×1024`, clean envelope, Era 1) |
| `adj01_7717665049883479326_music.mp3` | `468,209` | `f8ee67685d2519999fc8b17ff1e7b54127629f685bf0d9f65992f439e6f80039` | Dec 10 `13:22Z` #01 `music.playUrl` (`128k qt MP3`, `12.0 kHz` LP, Era 1) |
| `adj_02_7717440414684302623.mp4` | `2,589,438` | `261a55fdc26de6a9935e298e6f729c037ee2921f9a4de5dfd4cdc0e50cbae746` | Dec 9 `22:50Z` #02 check (`576×1024`, clean envelope, Era 1) |
| `adj02_7717440414684302623_music.mp3` | `468,209` | `b0cbe03c5c781c4783a13ffa385f94f692e04d4e5e93fdce1857af4d1dfeb434` | Dec 9 `22:50Z` #02 `music.playUrl` (`128k qt MP3`, `12.0 kHz` LP, Era 1) |
| `adj_04_7717385486313999646.mp4` | `3,722,541` | `253437a0605a6ba7b35fd6ff9976bbe3667d4ab00bb5eee0d686b637534f683b` | Dec 9 `19:17Z` #04 check (`576×1024`, `7A-16` 5 of 6, Era 1) |
| `adj_05_7717338514794351902.mp4` | `2,260,159` | `7937474c06123e52cc029175f96c80a5bff22a9f5e5361ad5d216f422ab12d56` | Dec 9 `16:15Z` #05 check (`576×1024`, `7A-16` 4 of 6, Era 1) |
| `adj_06_7717189405349350686.mp4` | `4,318,593` | `892d1e3fc2d7b3c6dcaffcd7cedc3d0d7ec53162d5ab82c3f30c35be5cb36bab` | Dec 9 `06:36Z` #06 check (`576×1024`, `7A-16` 3 of 6, Era 1) |
| `adj_07_7717025655593962765.mp4` | `2,870,324` | `d6886139175e712623a3940ba2db2f8dc7798db5ee41b5224a0ad523a8cfa3ee` | Dec 8 `20:01Z` #07 check (`576×1024`, `7A-16` 2 of 6, Era 1) |
| `adj_08_7716950907560283422.mp4` | `4,647,798` | `4ccf503d6e62b86b7d6fcf39830ea4eb30c77c57490ad8daa5a041c6afeb66b5` | Dec 8 `15:11Z` #08 check (`576×1024`, earliest `7A-16` 1 of 6, Era 1) |
| `adj08_7716950907560283422_music.mp3` | `464,865` | `69d7d6c89d5734c3c08842f9011ee3353caa70a7467aa65508894d0e3e567a4e` | Dec 8 `15:11Z` #08 `music.playUrl` (`128k qt MP3`, `12.0 kHz` LP, Era 1) |
| `adj_09_7716714693032725791.mp4` | `3,822,047` | `bc2574da7e7315cbc351a5a5871d0d48b81881f979d9cae2db374b23d22732f2` | Dec 7 `23:54Z` #09 check (`576×1024`, final `7A-15` 8 of 8, Era 1) |
| `adj09_7716714693032725791_music.mp3` | `464,865` | `1308eef5ebdc669e3082ef0c36a75880fccfab267711b5d14222f0783e31b749` | Dec 7 `23:54Z` #09 `music.playUrl` (`128k qt MP3`, `12.0 kHz` LP, Era 1) |
| `adj_10_7716674889645640974.mp4` | `3,034,910` | `1490eba3ec35e19a2ff7f2063e56032b27a3f1b32b2d9ea5f4ff7d185ed87101` | Dec 7 `21:20Z` #10 check (`576×1024`, `7A-15` 7 of 8, Era 1) |
| `adj_11_7716655672699424014.mp4` | `4,550,986` | `bbad4a315e62bd5c2302517ce09b8c5462f2ef446606dfa7c37cc07866ada901` | Dec 7 `20:05Z` #11 check (`576×1024`, `7A-15` 6 of 8, Era 1) |
| `adj_12_7716624047869578527.mp4` | `2,698,167` | `f8f13614a31b64dcb17d4f13564ee28756b501b84fac7eb74444f8a7d4cce398` | Dec 7 `18:02Z` #12 check (`576×1024`, `7A-15` 5 of 8, Era 1) |
| `adj_13_7716593357782306079.mp4` | `4,951,245` | `4d2c50f76dedb44be14742243afa4d3f112e13363f45a68779eebb9aad721ac9` | Dec 7 `16:03Z` #13 check (`576×1024`, `7A-15` 4 of 8, Era 1) |
| `adj_14_7716548426166521119.mp4` | `6,935,308` | `caa367edc60c88fddf30383c01643affb2633163203b5b6224dec75f5432b2c7` | Dec 7 `13:09Z` #14 check (`576×1024`, `7A-15` 3 of 8, Era 1) |
