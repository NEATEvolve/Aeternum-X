# Evidence Drop — `REPRESENTATIVE TRANSMISSION•001` (`@core.aeternum`) Forensic Verification (`2026-12-11`)

> [!IMPORTANT]
> **Status: `VERIFIED` (2026-12-11T11:37–11:51 UTC, passive public OSINT only; 0 CAPTCHAs / 0 login walls bypassed).**
> Local capture `ignored/Transmission-001.m4v` (`3,584,092` B, SHA-256 `ee45c07940f34188bc0c1e52bf7848bf82eea972c548fd674d4115f3a528a364`) is **bit-for-bit identical** to TikTok's live watermarked `download` tier of `@core.aeternum` video [`7717770120763936013`](https://www.tiktok.com/@core.aeternum/video/7717770120763936013) (`2026-12-10T20:09:58Z`, exact caption **`REPRESENTATIVE TRANSMISSION•001`**). Visible download-tier watermarks and live platform metadata confirm the handle **`@core.aeternum`** *(an earlier report spelling `"@core.aeternlum"` with an extra `l` was confirmed to be a transcription typo, not a separate copycat account)*.
>
> **Four breakthrough findings (`VERIFIED`):**
> 1. **Dual independent optical red-LED Morse code channels embedded in opposite corners (`0` ambiguous pulses across `912` body frames on watermark-free `1920×1080`):**
>    - **Channel 1 — Bottom-left red LED (`1080p` `(56, 1020)`, `2.067–28.633 s`):**
>      **`THE LIGHT BRINGER SHALL BRING THE SPARK`**
>      *(Connects [`7A-14`](../7A-14/README.md)'s `Protocol: LUCIFER` [Latin *Lucifer* = "Light-Bringer"] directly to [`7A-15`](../7A-15/README.md)'s `"spark of a revolution"`.)*
>    - **Channel 2 — Top-right red LED (`1080p` `(1860, 56)`, `2.067–24.733 s`, transmitted twice with a `1.200 s` pause):**
>      **`CODENAME AZRAEL`** (`CODENAME AZRAEL CODENAME AZRAEL`)
>      *(Links this first `@core.aeternum` transmission directly to [`7A-16`](../7A-16/README.md)'s `"Protocol: Azrael has been invoked."`)*
> 2. **Original live-action landscape (`16:9`) persona footage — zero borrowed third-party clips:** Unlike the portrait (`9:16`) borrowed-clip + black-envelope templates on `@arcana.aeternum`, `7717770120763936013` is an original `32.767 s` landscape recording of a real human wearing a glossy gold front-face mask (natural hair, ears, and jawline visible; no vertical forehead seam), black suit, white shirt, and **black tie** in a dark interior doorway — visually distinct from the earlier AI/rendered seated gold-helmet **red-tie** overlay on `@arcana.aeternum` ([TikTok-Gates](../../Accounts/TikTok-Gates/README.md)). There is no black envelope, no `"JANUARY 1ST, 6PM GMT"` card, no on-screen Base64 block, and `0` QR codes.
> 3. **14-card chromatic-glitch monologue (`48` words, `100%` audio-to-subtitle match, `0` hidden codes in speech, side channel, glitch frames, or text):** A pitch-disguised mono voice delivers 14 on-screen monospace lines (`"You wake each day... and call it freedom. ... Those who see them... find us."`), framed by reused analog TV-static bursts (`r = +0.949248`). Full `0–22.05 kHz` analysis of the live `128 kb/s` zero-SBR MP3 confirms **zero Spectrogram v1, v2, or v3 artwork, hidden tones, DTMF, backmasking, or whispers**, zero shared envelope audio against Era 1–3 baselines (`max |r| ≤ 0.0819`), and a deep speech/side-channel/glitch/cryptanalytic audit (detailed in §4) confirms **zero hidden codes embedded in the speech itself** (all hidden payloads reside exclusively in the two corner red-LED Morse channels).
> 4. **Shared `qt` / `TEEditor` mobile pipeline (`VERIFIED`):** `7717770120763936013_music.mp3` carries the same `qt` / `TEEditor = 2` / `Hw = 1` / `bitrate = 6912000` / `Lavf58.28.101` QuickTime mobile editor ID3 signature seen on `@arcana.aeternum` uploads (with `moov_pos = 65914817` indicating a `~65.9 MB` landscape master), `music.id` minted `10 s` before `createTime`, and the exact `+8,212`-sample (`+0.186213 s`) `elst` + LAME audio alignment (`r = 0.999075`). Cross-account network corroboration (`@arcana.aeternum` and `@initium.aeternum` reposts plus `t.me/aeternumsecret` Post 5 naming `@core.aeternum` the Society's official transmission page) is documented in [2026-12-11 OSINT & Radar](../../OSINT-And-Radar/2026-12-11/README.md).

- **Account:** `@core.aeternum` (`Core.Aeternum`, numeric ID `7704291364914086926`, unverified; watermark verified on `download` tier)
- **Account bio at capture (`2026-12-11T11:38:37Z`):** `The page is officially owned by the Aeternum now.`
- **Account totals at capture (video-detail `authorStats` / `authorStatsV2`):** `32,600` followers, `3` following, `63,200` hearts, `1` video *(first upload on `@core.aeternum`)*, `22` diggs *(video-detail omits `friendCount` as `0`; full 4-account profile graph is recorded in [2026-12-11 OSINT & Radar](../../OSINT-And-Radar/2026-12-11/README.md))*
- **Live URL:** `https://www.tiktok.com/@core.aeternum/video/7717770120763936013`
- **Upload timestamp (`createTime`):** `1796933398` → **`2026-12-10T20:09:58Z`**
- **Video snowflake timestamp (`7717770120763936013 >> 32`):** `1796933384` → **`2026-12-10T20:09:44Z`** (`14 s` before `createTime`)
- **Music snowflake timestamp (`7717770136933600031 >> 32`):** `1796933388` → **`2026-12-10T20:09:48Z`** (`10 s` before `createTime`, `4 s` after video snowflake)
- **Exact caption:** `REPRESENTATIVE TRANSMISSION•001` *(contains Unicode bullet `U+2022`; `0` hashtags)*
- **Live stats (`2026-12-11T11:38:37Z`, webpage rehydration JSON):** `playCount: 3,021`, `diggCount: 285`, `commentCount: 21`, `shareCount: 29`, `collectCount: 51`, `repostCount: 0` *(`yt-dlp` at `11:42Z`: `3,027` views, `285` likes, `21` comments, `29` shares)*

> [!NOTE]
> All raw `.m4v`, `.mp4`, `.mp3`, and unsanitized `.json` captures remain strictly local inside `ignored/` (excluded via `.gitignore`) to avoid committing raw media, signed CDN URLs, or personal identifiers. Because `7717770120763936013` is original campaign footage produced by `@core.aeternum` (zero third-party stock/creator clips), one watermark-free `1920×1080` reference frame, a subtitle montage, an optical Morse decode chart, an audio spectrogram audit, and a sanitized public metadata JSON are committed here per [How-The-Investigation-Works.md](../../../How-The-Investigation-Works.md).

---

## 1. Container, Multi-Tier Stream & QuickTime ID3 Audit (`VERIFIED`)

The archived local file `ignored/Transmission-001.m4v` (`3,584,092` B, SHA-256 `ee45c07940f34188bc0c1e52bf7848bf82eea972c548fd674d4115f3a528a364`, MD5 `45bc4150b413946d7d1a6ed42fb7e6f4`) is **bit-for-bit identical** to TikTok's live watermarked `download` stream of `7717770120763936013`.

All three audited MP4 tiers carry identical `moov`/`udta`/`meta` tags (`major_brand=isom`, `minor_version=512`, `aigc_info={"aigc_label_type":0}`, `comment=vid:v12044gd0000dcdga8vog65l04ftpilg`, `vid_md5=6a9bd1cea07b54d3f5e1ec03aa5d032d`, `encoder=Lavf58.76.100`, container `creation_time=0` / unset), exactly **`2` `trak` boxes (`1 smhd`, `1 vmhd`)**, **`983` decoded video frames at `30.000 fps` (`32.767 s` exact)**, `1,435,772` decoded stereo audio samples (`32.5572 s` at `44,100 Hz`), and **`0` trailing bytes**. `yt-dlp` additionally listed `bytevc1_540p_411655-{0,1}` (`1024×576`, `1,686,091` B) and `bytevc1_720p_602218-{0,1}` (`1280×720`, `2,466,612` B) alongside mirrored `-1` CDN endpoints. Notice the lexicographic `vid:` shard `dcdga8` (`v12044gd` bucket) advances cleanly past `@arcana.aeternum`'s Dec 10 `13:22Z` upload `dcdael` ([`7A-16`](../7A-16/README.md)).

| Tier / Format ID | Top-Level MP4 Boxes (Bytes) | Video Stream (`16:9` Landscape) | Audio Stream (`esds` `avgBitrate` / `ASC`) | Bytes | Trailing |
| --- | --- | --- | --- | --- | --- |
| `download` *(matches `ignored/Transmission-001.m4v`, watermarked `@core.aeternum`)* | `ftyp` `32`, `moov` `28,204`, `free` `8`, `mdat` `3,555,848` | H.264 High (`avc1`), `1024×576`, `30 fps`, `836 kb/s` | `HE-AACv2`, `44.1 kHz` stereo, `32 kb/s` (`32,046` / `eb8a0800`) | `3,584,092` | `0` |
| `h264_720p_895003-0` *(watermark-free)* | `ftyp` `32`, `moov` `28,111`, `free` `8`, `mdat` `3,637,670` | H.264 High (`avc1`), `1280×720`, `30 fps`, `823 kb/s` | `HE-AACv2`, `44.1 kHz` stereo, `64 kb/s` (`64,005` / `eb8a0800`) | `3,665,821` | `0` |
| `bytevc1_1080p_1807349-0` *(watermark-free)* | `ftyp` `28`, `moov` `28,729`, `free` `8`, `mdat` `7,373,912` | HEVC Main (`hvc1`), `1920×1080`, `30 fps`, `1,752 kb/s` | `HE-AACv2`, `44.1 kHz` stereo, `48 kb/s` (`48,023` / `eb8a0800`) | `7,402,677` | `0` |
| `music.playUrl` *(`original sound`)* | ID3v2.4.0 (`555` B; audio offset `565`; no ID3v1) | *(audio only)* | MP3 `44.1 kHz` stereo, `128 kb/s`, `32.758 s` (`1,444,608` samp) | `524,685` | `0` *(no `TAG`)* |

### `music.playUrl` QuickTime / `TEEditor` Provenance & `elst` Alignment (`VERIFIED`)

The live `128 kb/s` zero-SBR MP3 (`7717770120763936013_music.mp3`) embeds the same TikTok iOS QuickTime / `TEEditor` encoder pipeline observed across `@arcana.aeternum`'s direct uploads (such as [`7A-16`](../7A-16/README.md)):

```text
ID3v2.4.0 (555 bytes; audio begins at byte 565; has ID3v1: False)
  TXXX major_brand                   = qt  
  TXXX minor_version                 = 512
  TXXX compatible_brands             = qt  
  TXXX Hw                            = 1
  TXXX bitrate                       = 6912000
  TXXX mdat_pos                      = 28
  TXXX moov_pos                      = 65914817
  TXXX com.apple.quicktime.copyright = 300d9ed7582535b85b9018b602949676
  TXXX com.apple.quicktime.software  = {"publicMode":"1","TEEditor":"2","isFastImport":"0","alpha_split_type":"0","transType":"2","te_is_reencode":"1","source":"2"}
  TXXX maxrate                       = 0
  TXXX source                        = 2
  TXXX te_is_reencode                = 1
  TXXX writerType                    = -1
  TSSE                               = Lavf58.28.101
```

- **Master upload footprint:** `mdat_pos = 28` and `moov_pos = 65914817` (`~65.9 MB`) with `isFastImport = 0`, `transType = 2`, `te_is_reencode = 1`, `source = 2` are consistent with an externally edited high-bitrate `1920×1080` landscape QuickTime master imported into TikTok's mobile editor (`TEEditor = 2`) before upload.
- **Exact `elst` + LAME audio alignment:** All three MP4 tiers carry audio `elst` `media_time = 7,106 samples` (`0.16113 s`). Cross-correlating `music.mp3` against `bytevc1_1080p` (`2–10 s`) measures a lag of **`+8,212 samples` (`+0.186213 s`, `r = +0.999075`; vs `download`: `+8,212 samples`, `r = +0.998377`)** — matching `elst` (`7,106`) + standard LAME encoder delay (`1,105`) = **`8,211 samples`** to within `1 sample` (`0.023 ms`).

---

## 2. Dual Optical Red-LED Morse Code Transmissions (`VERIFIED`)

![](t001_dual_morse_timeline.png)

*Full optical extraction on watermark-free `1920×1080` `bytevc1_1080p` (`15×15` mean `R − G` at bottom-left `(56, 1020)` [peak `(72, 1016)`] and top-right `(1860, 56)`, `30.000 fps`, `f = 38–949`). Identical decodes reproduce on the `1024×576` watermarked `ignored/Transmission-001.m4v` at `(30, 544)` and `(992, 30)`.*

Two persistent, independently keyed red indicator LEDs appear in opposite corners of the dark frame throughout the speaker segment (`1.267–31.667 s`). Both begin transmitting simultaneously at **`f = 62` (`2.067 s`)** using clean ITU-R M.1677-1 `1:3:7` Morse timing (`~83–89 ms` unit / `~14.2 WPM`, with `0` ambiguous pulses of length `5` or `6` frames and a `>98`-unit empty gap in `R − G` separating OFF and ON states). The top-left (`max R − G = 1`) and bottom-right (`max R − G = 2`) corners on watermark-free `1080p` carry **zero** blinking dots.

| Channel & Corner ROI (`1080p` / `576p`) | Active Window (Frames / Time) | OFF Max / ON Min `R − G` (Margin) | Dot / Dash Lengths (Frames @ 30 fps) | Intra / Letter / Word Gaps (Frames) | Decoded Plaintext |
| --- | --- | --- | --- | --- | --- |
| **Ch. 1: Bottom-Left Red LED** `(56, 1020)` / `(30, 544)` | `f = 62..859` (`2.067–28.633 s`) | `22.39` / `123.03` (**`100.64`**) | `64` dots: `1–4 f` (mean `2.67 f = 89.1 ms`); `26` dashes: `7–9 f` (mean `7.54 f = 251.3 ms`, `2.82×`; `0` in `5–6 f`) | Intra `1–4 f` (mean `2.47 f`); Letter `7–8 f` (mean `7.15 f`, `2.89×`); Word `16–18 f` (`0.533–0.600 s`) | **`THE LIGHT BRINGER SHALL BRING THE SPARK`** |
| **Ch. 2: Top-Right Red LED** `(1860, 56)` / `(992, 30)` | `f = 62..742` (`2.067–24.733 s`) | `24.19` / `126.59` (**`102.40`**) | `36` dots: `1–4 f` (mean `2.42 f = 80.6 ms`); `32` dashes: `7–9 f` (mean `7.31 f = 243.8 ms`, `3.03×`; `0` in `5–6 f`) | Intra `2–4 f` (mean `2.67 f`); Letter `7–9 f` (mean `7.54 f`, `2.82×`); Word `18 f` (`0.600 s`); Repeat pause `36 f` (`1.200 s`) | **`CODENAME AZRAEL CODENAME AZRAEL`** *(×2 repeat)* |

### Exact Verified Morse Sequences

- **Channel 1 (Bottom-Left, `39` characters including spaces):**
  ```text
  - .... . / .-.. .. --. .... - / -... .-. .. -. --. . .-. / ... .... .- .-.. .-.. / -... .-. .. -. --. / - .... . / ... .--. .- .-. -.-
  T  H   E    L    I   G   H   T    B    R   I   N   G   E  R    S    H   A   L    L      B    R   I   N   G      T  H   E    S   P    A  R   K
  ```
- **Channel 2 (Top-Right, `15` characters transmitted twice — Pass 1 `2.067–12.800 s`, `36 f` / `1.200 s` gap, Pass 2 `14.033–24.733 s`):**
  ```text
  -.-. --- -.. . -. .- -- . / .- --.. .-. .- . .-..   [36f = 1.200s]   -.-. --- -.. . -. .- -- . / .- --.. .-. .- . .-..
   C    O   D  E N  A  M  E    A   Z   R   A E  L                       C    O   D  E N  A  M  E    A   Z   R   A E  L
  ```

### Cross-Transmission Lore Link (`VERIFIED`)

The two optical Morse channels directly unify the preceding `7A-14`..`7A-16` Base64 quartet from `@arcana.aeternum`:
- **`CODENAME AZRAEL`** maps directly to [`[TRANSMISSION // 7A-16]`](../7A-16/README.md) (`"Protocol: Azrael has been invoked."`), identifying this transmission's codename/speaker.
- **`THE LIGHT BRINGER SHALL BRING THE SPARK`** unites [`[TRANSMISSION // 7A-14]`](../7A-14/README.md) (`"Protocol: LUCIFER has been invoked."` — Latin *Lucifer* = *"Light-Bringer"*) with [`[TRANSMISSION // 7A-15]`](../7A-15/README.md) (`"They do not want you to discover the Gate, for beyond it lies the spark of a revolution."`). Note that `t.me/aeternumsecret` Post 5 (`id=13`, `2026-12-10T21:12:50Z`, [2026-12-11 OSINT & Radar](../../OSINT-And-Radar/2026-12-11/README.md)) explicitly distinguishes this opening broadcast on `@core.aeternum` from the upcoming appearance of the *"primary Representative"* scheduled *"between 15 and 20 December"*.

*Note on sub-frame timing quantization:* Isolated 1-frame ON pulses (`f = 84, 144, 204, 264, 294, 414, 444, 564, 594, 744` on BL — every one congruent to `24 mod 30`, with `R − G = 128.8–139.2` bounded by `9.4–18.1` OFF neighbors) arise from rendering an `~83.3 ms` (`1/12 s` = `2.5`-frame) Morse clock into a `30 fps` timeline rather than noise; removing or shifting the threshold anywhere between `25` and `120` produces the exact same two decoded strings with `0` bit errors.

---

## 3. Visual Scene Audit, Persona Comparison & Negative Scans (`VERIFIED`)

![](t001_representative_frame.png)

*Raw watermark-free `1920×1080` frame from `bytevc1_1080p` at `t = 14.633 s` (`f = 439`), capturing the live-action gold-masked speaker, crisp subtitle card `#07` (`"Do not wait for the fall."`), and both bottom-left (`R − G = 133.4`) and top-right (`R − G = 138.0`) red Morse LEDs illuminated simultaneously.*

### Scene Timeline (`30.000 fps`, `983` Frames = `32.767 s`)

1. **Intro analog TV static (`f = 0–26`, `0.000–0.867 s`):** Full-screen blue/cyan-tinted broadcast snow displaying a `24 fps`-in-`30 fps` cadence (every 5th frame duplicated: `f = 1, 6, 11, 16, 21` show `diff ≤ 0.85` vs `54–66` on active noise frames). Temporal averaging (`f = 0–25`) confirms pure noise (`p2 = 97.85`, `p98 = 158.42`) with zero embedded image or text.
2. **VHS scanline resolve (`f = 27–37`, `0.900–1.233 s`):** Horizontal tracking lines (`f = 33`) and pixelated glitch materialization (`f = 34–37`) reveal the dimly lit interior room.
3. **Continuous single-shot monologue (`f = 38–950`, `1.267–31.667 s`):** Uninterrupted front-facing shot of the gold-masked figure delivering `14` subtitled lines while both corner red LEDs transmit Morse (`f = 62–859`).
4. **Outro analog TV static (`f = 951–982`, `31.700–32.733 s`):** Hard cut (`diff = 113.16`) back to `24 fps`-in-`30 fps` TV snow (`f = 955, 960, 965, 970, 975, 980` duplicated). A fixed bright lens-flare smudge baked into the outro static overlay at `1080p` `(1735, 38)` (`32/32` frames, `BGR = [254, 251, 228]`) contains no glyphs, letters, or symbols.

### Original Live-Action Filming vs Earlier `@arcana.aeternum` Gold-Mask Overlay (`VERIFIED`)

- **Live-action micro-motion proof (`1080p`, `f = 45–945`, `901` frames):** Across the face/mask ROI (`x = 740..1180, y = 180..680`), **zero** static freeze frames occur (`min MAD = 0.557`, `median = 2.888`, `max = 11.063`), and the bright specular highlight centroid on the mask drifts naturally across `15.63 px` horizontally and `67.14 px` vertically due to subtle breathing and head movement.
- **Distinct visual persona/production:** Comparing `t001_representative_frame.png` against the isolated gold-masked figure overlaid on `@arcana.aeternum` uploads ([`isolated_gold_mask_arc28_minus_ini32.png`](../../Accounts/TikTok-Gates/isolated_gold_mask_arc28_minus_ini32.png)) shows clear physical differences:
  - *Earlier `@arcana.aeternum` overlay:* Seated figure in an ornate carved armchair wearing a smooth full-head gold helmet with a vertical center forehead seam and a **red tie** (consistent with a static AI/rendered portrait).
  - *`Transmission-001` (`@core.aeternum`):* Real human filmed in a plain dim residential/interior room with an open dark doorway behind their right shoulder, visible natural dark hair, real ears, and jawline beneath a glossy front-face gold mask (no vertical forehead seam), wearing a **black tie**.

### Exhaustive Secondary Visual Negative Checks (`VERIFIED`)

- **On-screen Base64 / `[TRANSMISSION // ...]` header: ABSENT.** Full-frame temporal averaging across `f = 45–945` on watermark-free `1080p` (and `5×` contrast stretch) confirms zero faint text in the top strip (`y = 0..120`, `max = 28.94 / 255`), bottom margin below subtitles (`y = 1025..1080`, `max = 20.66`), left wall (`x = 0..350`, `max = 20.35`), or right wall (`x = 1550..1920`, `max = 21.82`).
- **Envelope / `"JANUARY 1ST, 6PM GMT"` invitation card: ABSENT.**
- **QR codes: ABSENT.** `cv2.QRCodeDetector` scanned raw and grayscale-inverted frames across the full video (every 5th body frame plus every single intro/outro static frame) and returned **`0` decoded QR payloads** (`15` empty-decode geometric false-positive quads from background/mask contours).
- **External handles, URLs, Telegram links, domains, or wallets inside video frames: NONE** (other than TikTok's platform `@core.aeternum` watermark on the `download` tier).

---

## 4. Verbatim Spoken & On-Screen Subtitle Transcript (`VERIFIED`)

![](t001_subtitles_montage.png)

*All `14` monospace chromatic-glitch subtitle cards extracted from watermark-free `1920×1080` `bytevc1_1080p` (`x = 460..1460, y = 890..1000`), selecting the lowest-chromatic-aberration sharp frame within each card's active interval.*

Direct multimodal listening to `ignored/Transmission-001.m4v` and live `128 kb/s` `music.mp3` (independently cross-checked with local Whisper `tiny.en` ASR) confirms that **every spoken word matches the 14 on-screen monospace subtitle cards 1-for-1**. Each card enters and exits with brief red/cyan horizontal RGB glitch distortion.

| # | Active Frames (`30 fps`) | Time Window (`s`) | Duration (`s`) | Verbatim On-Screen & Spoken Text |
| --- | --- | --- | --- | --- |
| 01 | `f = 060–078` | `2.000–2.600` | `0.633` | `You wake` |
| 02 | `f = 087–107` | `2.900–3.567` | `0.700` | `each day...` |
| 03 | `f = 132–164` | `4.400–5.467` | `1.100` | `and call it freedom.` |
| 04 | `f = 189–224` | `6.300–7.467` | `1.200` | `You obey the clock.` |
| 05 | `f = 246–269` | `8.200–8.967` | `0.800` | `The feed.` |
| 06 | `f = 295–339` | `9.833–11.300` | `1.500` | `The rules you never wrote.` |
| 07 | `f = 420–462` | `14.000–15.400` | `1.433` | `Do not wait for the fall.` |
| 08 | `f = 513–562` | `17.100–18.733` | `1.667` | `You have already fallen,` |
| 09 | `f = 591–634` | `19.700–21.133` | `1.467` | `and you became a puppet` |
| 10 | `f = 645–673` | `21.500–22.433` | `0.967` | `for the authority.` |
| 11 | `f = 735–761` | `24.500–25.367` | `0.900` | `But strings` |
| 12 | `f = 774–799` | `25.800–26.633` | `0.867` | `can be cut.` |
| 13 | `f = 849–878` | `28.300–29.267` | `1.000` | `Those who see them...` |
| 14 | `f = 909–937` | `30.300–31.233` | `0.967` | `find us.` |

> **Full Verbatim Transcript:**
> *"You wake each day... and call it freedom. You obey the clock. The feed. The rules you never wrote. Do not wait for the fall. You have already fallen, and you became a puppet for the authority. But strings can be cut. Those who see them... find us."*

- **Reversed audio check (`VERIFIED` NEGATIVE):** Direct listening to the time-reversed waveform confirms purely unintelligible backwards English of the forward monologue with zero backmasked messages.

### Speech, Subtitle-Glitch & Side-Channel Hidden-Code Audit (`VERIFIED` NEGATIVE)

**Bottom line:** **No hidden codes exist in the spoken monologue, voice track, `L − R` side channel, subtitle glitch frames, text structure, or LED-to-word timing.** Every verified hidden payload in `REPRESENTATIVE TRANSMISSION•001` resides exclusively in the two corner optical red-LED Morse channels (§2). All acoustic, visual, and cryptanalytic checks below were calibrated against synthetic positive controls and empirical null distributions (full machine-readable results in `speech_code_audit` inside [t001_metadata_sanitized.json](t001_metadata_sanitized.json)):

| Audit Layer | Methods & Coverage | Controls / Null Calibration | Result (`VERIFIED`) |
| --- | --- | --- | --- |
| **De-pitch-shifted voice & verbatim re-check** | Live `128 kb/s` zero-SBR MP3 (original voiced median `F0 = 102.44 Hz`, p10–p90 `92.84–111.11 Hz`) shifted UP `+2, +4, +6, +8` semitones via both tempo-preserving phase vocoder and artifact-free resampling, plus harmonic-suppressed residual & `>2 kHz` boost; direct listening + Whisper `tiny.en` cross-check | `128k MP3` vs `bytevc1_1080p` `<5 kHz` speech `r = +0.999285` | **NEGATIVE:** `100%` 1-for-1 match to all `14` cards (**`48` words**, `8` sentences, `185` letters); `0` altered syllables, whispered asides, or masked second voice |
| **Stereo `L − R` side channel & sub-band microscopy** | Raw MPEG header parse (`1,254/1,254` frames `Joint Stereo [MS]`), full-scale `+66.2 dB` `L − R` normalization/audition/spectrogram, `NFFT = 65536` (`0.673 Hz/bin`) sub-`100 Hz` PSD, active-speech `2.0–31.3 s` narrowband scan (`NFFT = 8192`), 16-pair Goertzel DTMF scan, and 1×/4×-slowed pause-click & CRT-sweep zoom | Synthetic `−45 dBFS` `4.2 kHz` CW (`+36.5 dB` prom) & `18.5 kHz` (`+61.7 dB`) carriers + `−24 dBFS` DTMF tones all detected | **NEGATIVE:** `78.49%` of samples have `|L − R| < 1e-7` (`L` vs `R` speech `r = +0.999973`), and `L − R` of `128k MP3` vs `48k HE-AACv2` (`1080p`) correlates at **`r = +0.000227`** — proving pure uncorrelated codec quantization clicks (Whisper `""`); `0` infrasound, `4–16 kHz` CW/FSK, or DTMF hits; pause clicks stem from a `2.300 s` looped room-tone bed (`r = +0.9912` at `11.500 s` lag); CRT sweeps (`max |r| = 0.0326`) carry no micro-speech |
| **Subtitle entry, exit & mid-card glitch frames** | All `983` frames (`f = 38–950` body) of watermark-free `1920×1080` `bytevc1_1080p` scanned; visual character-by-character montage audit of all entry (`3–4 f/card`) & exit (`2 f/card`) glitch frames plus all `132` interior frames (`fs+4..fe−2`) with `MAD > 10` (including all `7` 1-frame mid-card shear pulses `MAD > 15`: `#04 f=221` [`25.98`], `#06 f=315` [`24.45`], `#07 f=456` [`39.47`], `#08 f=550` [`22.90`], `#09 f=597` [`26.61`], `#12 f=785` [`26.38`], `#14 f=926` [`24.74`], plus `#08` exit `f=561`) | `0` inter-card subtitle-band anomalies outside the `14` verified windows | **NEGATIVE:** `100%` of glitch frames are standard horizontal-scanline shear + red/cyan RGB split of the verbatim string; `0` swapped glyphs, alternate symbols, or colored letters |
| **Linguistic, classical, ELS, numeric & book ciphers** | **`6,296`** hypotheses across `25` extracted streams: `4,549` classical (raw, reversed, `25` Caesar/ROT, Atbash, Rail Fence `2–5`, Vigenère/Beaufort/Autokey over `29` keys incl. `AZRAEL`, `LUCIFER`, `AETERNUM`, `ARCANA`, `CORE`, `SPARK`, `GATE`, `LIGHT`, `FREEDOM`, `PUPPET`, `STRINGS`, `AUTHORITY`, `CLOCK`, `FEED`, `001`, `7A14`–`7A17`, `SOCIETY`), `1,710` ELS/skip/index (`k = 2..20` words, `k = 2..40` letters fwd/rev, primes/Fibonacci/squares/triangular/powers of `2`), `37` binary/Baconian/A1Z26/Morse/book encodings on word lengths, card word counts, durations & gaps | **`6/6` (`100%`)** synthetic positive controls (`THEGATEISOPENX`, ROT13 `AZRAELBRINGKEY`, Vig `FINDTHESECRETX`, Rail3 `BREAKTHECHAINS`, ELS-7 `SPARKLIGHTGATE`, Baconian `GATEOPEN`) detected `> null p99` (`+9.39` to `+14.36`); `N = 300` family-wise null | **NEGATIVE:** Every family falls cleanly inside random null noise — short streams family-wise `p = 0.432` (best `−0.554` vs null `p95 = +1.493`), long streams `p = 0.656`, ELS/skip `p = 0.257`, binary/Baconian `p = 0.407`, straddling words `1` (`WHOSE`) vs null mean `2.12` (`p = 0.908`), `0` lore anagrams |
| **Morse-to-word timing & web quote origin** | Exact frame alignment of BL (`f = 62–859`) & TR (`f = 62–384`, `421–742`) word/letter spans and LED states against all `14` cards & `48` words; passive web search across `6` exact-phrase queries | `10,000`-trial permutation & rigid-shift test on `9` non-initial Morse word starts | **NEGATIVE:** Shared onset at `f = 62` (`2.067 s`, `2 f` after Card `#01` at `2.000 s`) and TR Pass 2 at `f = 421` (`323 f + 36 f` gap, `1 f` after Card `#07` at `14.000 s`) are timeline arithmetic (`p = 0.066` uniform / `p = 0.083` rigid shift; LED-state word subsets score `−8.112` to `−6.186` [`both_active −8.112`, `bl_only −6.186`, `tr_only −7.672`, `neither −7.462`]); **`0`** web matches confirm original campaign copy |

- **Key verified non-meaningful extracted streams:** `14` card 1st letters `YEAYTTDYAFBCTF` (`2nd`: `OANOHHOONOUAHI`, `last`: `EYMKDELNTYSTMS`); `8` sentence / capitalized-word 1st letters `YYTTDYBT` (`last`: `MKDELYTS`); `48` word 1st letters `YWEDACIFYOTCTFTRYNWDNWFTFYHAFAYBAPFTABSCBCTWSTFU`; card word counts `[2, 2, 4, 4, 2, 5, 6, 4, 5, 3, 2, 3, 4, 2]` (A1Z26 `BBDDBEFDECBCDB`); inter-card frame gaps `[9, 25, 25, 22, 26, 81, 51, 29, 11, 62, 13, 50, 31]`; absent alphabet letters `JQXZ` (standard for a `185`-letter English text); strict phonetic proxies `UUU4UUA4BC` (`You`, `for`, `a`, `be`, `see`); ellipses (`...`) occur exclusively on cards `#02` (`"each day..."`) and `#13` (`"Those who see them..."`), matching the speaker's `0.83 s` and `1.03 s` dramatic mid-sentence pauses.

---

## 5. Audio Forensics, `0–22.05 kHz` Spectrogram & Baseline Cross-Correlation (`VERIFIED`)

![](t001_spectrogram_128k.png)

*4-panel audit of live `128 kb/s` zero-SBR MP3 (`7717770120763936013_music.mp3`): (A) full `0–22.05 kHz` STFT (`nperseg = 2048`), (B) high-contrast `0–16.0 kHz` view (`−120` to `−40 dB`), (C) `0–4.0 kHz` pitch-shifted speech harmonics & noise-gated silent pauses, and (D) Welch PSD curves across intro/outro static, speech, and pauses.*

- **No Spectrogram v1, v2, or v3 (`VERIFIED`):** Full `0–22.05 kHz` and ultra-high-contrast (`−120` to `−40 dB`) `0–16.0 kHz` inspection of both `ignored/Transmission-001.m4v` (`32k HE-AACv2`) and the live `128 kb/s` zero-SBR MP3 confirms **zero spectrogram artwork, hidden text, audio Morse tones, or DTMF**. Above `16.0 kHz` (`16.5–22.05 kHz`), the `128 kb/s` MP3 sits cleanly at the LAME noise floor (`−144.56 dB/Hz`).
- **Noise-gated inter-sentence pauses & `2.300 s` ambient loop (`VERIFIED`):** Between spoken groups (`12.2–13.8 s`, `23.0–24.2 s`, `27.0–28.1 s`), the DAW noise gate clamps the track to `−114.4` to `−136.9 dB/Hz`. Two tiny residual transients at `12.57 s` (`−56.3 dBFS`, `~12.39 s` video) and `24.07 s` (`−56.2 dBFS`, `~23.89 s` video) — along with the surrounding quiet pause bed — belong to an exact **`2.300 s` (`101,430`-sample) looped room-tone clip** (`Pause 1` vs `Pause 2` at `5 × 2.300 s = 11.500 s`: `r = +0.9912`, click pair `r = +0.9662`; `Pause 2` vs `Pause 3` at `4.600 s`: `r = +0.9889`; `Pause 1` vs `Pause 3` at `13.800 s`: `r = +0.9931`) and were auditioned at 1× and 4×-slowed speeds, confirming ordinary ambient loop ticks with zero hidden speech or whispers.
- **Effectively mono mix:** Full-clip stereo difference is near-zero (`L − R` RMS = `0.000491` on `128k MP3`; `0.000244` on `download` `.m4v`).
- **Intro/outro static SFX reuse (`VERIFIED`):** Cross-correlating the intro static (`0.2–1.2 s`) against the outro static (`31.85–32.73 s`) on `128k MP3` yields **`r = +0.949248`** over `0.710 s` (`31,302` samples), proving the same static SFX asset brackets both ends of the monologue (paired with short downward CRT/tape power-down sweeps at `~1.05–1.22 s` and `~31.35–31.63 s`).
- **Zero shared envelope SFX vs Era 1–3 (`VERIFIED`):** Sliding normalized cross-correlation of the full `Transmission-001` audio against the `8 s` envelope audio baselines returns pure noise: **Era-1 `7A-17`** `max |r| = 0.081858`, **Era-2 `Download` (Spec v1)** `max |r| = 0.030377`, **Era-3 `Newest` (Spec v2)** `max |r| = 0.027595`.

### Live `128 kb/s` MP3 Welch PSD (`nperseg = 2048`, `dB/Hz`) & MP4 SBR Verification

| Segment (`128k MP3`) | `0.05–1.5 kHz` | `1.5–5.5 kHz` | `5.5–11.5 kHz` | `11.5–16.0 kHz` | `16.0–22.0 kHz` |
| --- | --- | --- | --- | --- | --- |
| Intro static (`0.1–1.1 s`) | `−62.73` | `−65.87` | `−72.18` | `−83.67` | `−144.51` |
| Spoken monologue (`2.0–6.0 s`) | `−63.98` | `−81.02` | `−93.37` | `−116.30` | `−144.60` |
| Silent pause #1 (`12.2–13.8 s`) | `−114.40` | `−125.66` | `−129.28` | `−133.17` | `−144.93` |
| Silent pause #2 (`23.0–24.2 s`) | `−116.08` | `−127.34` | `−131.32` | `−136.92` | `−145.14` |
| Silent pause #3 (`27.0–28.1 s`) | `−118.42` | `−128.66` | `−133.29` | `−136.84` | `−145.30` |
| Outro static (`31.8–32.7 s`) | `−62.96` | `−66.06` | `−72.36` | `−83.88` | `−144.50` |

*Band-by-band waveform correlation against the `+8,212`-sample aligned `128k MP3` confirms standard TikTok HE-AACv2 SBR synthesis crossovers (`32k download` crosses into SBR near `7–8 kHz`: `5.5–8.0 kHz r = +0.5772`, `8.0–8.6 kHz r = +0.0118`; `48k bytevc1_1080p` crosses at `8.6 kHz`: `8.0–8.6 kHz r = +0.7317`, `8.6–10.0 kHz r = −0.0301`), while `100–1,500 Hz` matches at `r = +0.9994` (`1080p`) and `r = +0.9990` (`download`).*

---

## 6. File Inventory & SHA-256 Checksums

### Committed Artifacts (`Evidence/Transmissions/001/`)

All four PNGs are stripped strictly to `[IHDR, IDAT..., IEND]` with validated `zlib.crc32` checksums (`0` `tEXt`/`iTXt`/`zTXt`/`eXIf`/`tIME`/`pHYs`/`sRGB`/`gAMA` chunks and `0` trailing bytes). All text and JSON files are pure UTF-8 LF (`0` `\r` bytes).

| File | Bytes | SHA-256 | Description |
| --- | --- | --- | --- |
| [t001_representative_frame.png](t001_representative_frame.png) | `506,070` | `17198d25e8d1b6615b2c6db2526e4c15af152aea30b59d633c28871c0604cf25` | Raw watermark-free `1920×1080` frame (`f = 439`, `14.633 s`) showing gold-masked speaker, `"Do not wait for the fall."`, and both corner red Morse LEDs ON |
| [t001_dual_morse_timeline.png](t001_dual_morse_timeline.png) | `401,112` | `b21ebe62df3b11c1d33913654d2ef639fe8d57c7303ae938a233188374926898` | Watermark-free `1080p` LED crops, bimodal `R − G` histogram (`98.8`-unit zero-count gap), and full character-annotated optical Morse timelines for both corners |
| [t001_subtitles_montage.png](t001_subtitles_montage.png) | `729,546` | `d471ab808c3c750e45b74dfbd28cf509886a3ff8b1a865d9d292f5602b33f806` | `1920×1080` watermark-free montage of all `14` on-screen monospace subtitle cards (`#01`–`#14`) with exact frame and second intervals |
| [t001_spectrogram_128k.png](t001_spectrogram_128k.png) | `3,777,093` | `809258a8fa3d66cf4eeceb43b5719e1bc4a22306e85e11457e3ee63a0d56f335` | 4-panel `0–22.05 kHz` / `0–16.0 kHz` spectrogram and Welch PSD audit of live `128 kb/s` zero-SBR `qt` MP3 (`music.playUrl`) |
| [t001_metadata_sanitized.json](t001_metadata_sanitized.json) | `45,762` | `62c596b1581cfed0d75975d0295362d94697505fdab0b88db5d16dba073638cd` | Sanitized public metadata, multi-tier container & ID3 audit, complete character-by-character dual Morse decode, 14-card transcript, deep speech/glitch/side-channel/cipher audit (`speech_code_audit`), and audio metrics |

### Local Raw Captures (Gitignored Local Capture Archive under `ignored/`, Not Committed)

| Local Filename *(gitignored under `ignored/`)* | Bytes | SHA-256 | Role |
| --- | --- | --- | --- |
| `ignored/Transmission-001.m4v` | `3,584,092` | `ee45c07940f34188bc0c1e52bf7848bf82eea972c548fd674d4115f3a528a364` | Primary user-provided local `.m4v` (`1024×576` H.264 watermarked `@core.aeternum`, `32k HE-AACv2`; bit-for-bit identical to live `download` tier) |
| `ignored/2026-12-11_transmission_001/7717770120763936013_download.mp4` | `3,584,092` | `ee45c07940f34188bc0c1e52bf7848bf82eea972c548fd674d4115f3a528a364` | Live `download` tier confirming exact SHA-256 identity with `ignored/Transmission-001.m4v` |
| `ignored/2026-12-11_transmission_001/7717770120763936013_h264_720p.mp4` | `3,665,821` | `c4b752ce2c5e900a7f2425fa1ce5b8a2adf163ad29f4eb36e9fc6ca1fd9e1804` | Live watermark-free `h264_720p_895003-0` (`1280×720` H.264, `64k HE-AACv2`) |
| `ignored/2026-12-11_transmission_001/7717770120763936013_bytevc1_1080p.mp4` | `7,402,677` | `9636f76608c5d6cd28ff2780b7233d79269a1463722f760838530522470774c3` | Live watermark-free `bytevc1_1080p_1807349-0` (`1920×1080` HEVC, `48k HE-AACv2`) used for unobstructed dual-Morse & subtitle verification |
| `ignored/2026-12-11_transmission_001/7717770120763936013_music.mp3` | `524,685` | `0bb527281df6eb9f792ed21e50ce8574847bbffcf7b1b39ea959a2b016546ca4` | Live `music.playUrl` (`128k MP3`, direct `qt` / `TEEditor` zero-SBR audio) |
| `ignored/2026-12-11_transmission_001/7717770120763936013_meta.json` | `19,356` | `11b3ec1b1f08cff4ca6ba72f2e9c91875caeed134bd7c9e087fabc85d236514f` | Raw `yt-dlp --dump-json` metadata for `7717770120763936013` |
| `ignored/2026-12-11_transmission_001/7717770120763936013_rehydration.json` | `305,109` | `eedda32b52420b0ddebdbba79525c66d7efb3a6bcfae69dd7f47b241ff4403d6` | Raw webpage `__UNIVERSAL_DATA_FOR_REHYDRATION__` JSON for `7717770120763936013` |
