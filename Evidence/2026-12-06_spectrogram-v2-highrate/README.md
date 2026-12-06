# Evidence Drop — Spectrogram v2 Full 5-Row Recovery via High-Bitrate Audio (`2026-12-06`)

> [!IMPORTANT]
> **Status: `VERIFIED` (2026-12-06T20:22–20:36 UTC, 0 CAPTCHAs / 0 login walls bypassed).**
> Retrieving TikTok's higher-bitrate public streams for `@arcana.aeternum` — specifically **`128 kb/s MP3` (`music.playUrl`, zero SBR, lowpass `~15.5 kHz`)** and **`96 kb/s HE-AAC v1` (`bytevc1_720p` / `bytevc1_1080p`, core AAC up to `~9.65 kHz`)** — completely bypasses the `32 kb/s HE-AACv2` `6.89 kHz` SBR wall documented in [2026-12-06_spectrogram-v2-hidden-text](../2026-12-06_spectrogram-v2-hidden-text/README.md) and recovers **all 5 rows of Spectrogram v2 verbatim** across **three independent Dec 6 uploads** (`Dog1`, `Newest`, and a newly posted 46th video `7716288732235681038`).

> [!NOTE]
> All raw downloaded `.mp4`, `.mp3`, and `.bin` files remain strictly local inside `ignored/` (excluded via `.gitignore`). Only 4 derived, metadata-stripped PNG spectrogram plots (`1.0–6.3 MB` each; `0` `tEXt`/`iTXt`/`zTXt`/`eXIf`/`tIME` chunks) are committed here.

---

## 1. Complete Recovered Text (`VERIFIED`)

```text
CURIOSITY LED YOU
BENEATH THE SURFACE.
STRANGE HOW IT
VANISHES WHEN THE
SUBJECT IS AUTHORITY.
```

| Row | Prior `32 kb/s` Status | Active Band (`-10 dB` peak, `128k MP3`) | Height / Center (Hz) | Video-Sync Span (`s`)\* | MP3 Native Span (`s`)\* | Chars *(incl. spaces/punct.)* | Recovery Verification | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Row 5** *(top)* | Obscured by SBR | `10,379.0 – 11,412.6 Hz` | `1,033.6` / `10,895.8` | `~24.16 – 27.941` | `~24.35 – 28.127` | `17` | `128k MP3` (×3 uploads; `r=1.000` Dog1/Newest, `r=0.998` Latest; SBR env `r=0.772` in `96k HE-AAC`) | **`VERIFIED`** |
| **Row 4** | Obscured by SBR | `8,354.9 – 9,345.4 Hz` | `990.5` / `8,850.1` | `~24.16 – 28.538` *(incl. `.`)* | `~24.35 – 28.724` | `20` | `128k MP3` (×3 uploads) **+** `96k HE-AAC` core AAC (`r=0.993`) **+** `64k HE-AAC v1` (`r=0.986`) | **`VERIFIED`** |
| **Row 3** | Partial `[~7–8 chars] [H]OW IT` | `6,201.6 – 7,321.3 Hz` | `1,119.7` / `6,761.4` | `~24.16 – 27.281` | `~24.35 – 27.467` | `14` | `128k MP3` (×3 uploads) **+** `96k HE-AAC` (`r=0.986`) **+** `64k HE-AACv2` (`r=0.974`) | **`VERIFIED`** |
| **Row 2** | `VERIFIED` | `4,177.4 – 5,297.2 Hz` | `1,119.7` / `4,737.3` | `~24.16 – 27.943` | `~24.35 – 28.129` | `17` | All 5 tiers (`r=0.961–0.993` vs `128k MP3`) | **`VERIFIED`** |
| **Row 1** *(bottom)* | `VERIFIED` | `2,153.3 – 3,186.9 Hz` | `1,033.6` / `2,670.1` | `~24.16 – 28.755` *(incl. `.`)* | `~24.35 – 28.941` | `21` | All 5 tiers (`r=0.950–0.991` vs `128k MP3`) | **`VERIFIED`** |
| **Above Row 5** | Uncheckable (SBR) | `11,413 – 15,500 Hz` | Empty headroom (`4.09 kHz`) | `20.3 – 28.9` | `20.5 – 29.1` | `0` | Quiet mean PSD `-91.98` to `-112.27 dB` vs Era-1 clean `-90.72` to `-110.44 dB` (no Row 6 or Row 7) | **`VERIFIED`** |

\* *Timeline note:* Native `128 kb/s MP3` (`music.playUrl`) lags the `.m4v` / H.264 MP4 container audio by exactly **`+8,211 samples` (`+0.18619 s` at `44,100 Hz`)** (`bytevc1` HEVC MP4 tracks lag H.264 `.m4v` by **`+2,048 samples` / `+0.04644 s`**). All plots in this drop align audio to the **video-synchronized `.m4v` timeline** for direct continuity with the prior drop. Mean row center-to-center spacing is **`2,056.4 Hz`** (individual deltas `2,067.2`, `2,024.1`, `2,088.7`, `2,045.7 Hz`; row-zoom strip headers show the nominal `~2,024 Hz` prior-drop references while spanning `1,800 Hz` per strip around each full row). All 5 rows are left-aligned at `~24.16 s`; notably, both 17-character rows (`CURIOSITY LED YOU` and `VANISHES WHEN THE`) terminate at the exact same timestamp (`27.941 s` vs `27.943 s`), and `STRANGE` (`7` chars) confirms the prior partial bracket `[~7–8 chars]`.

### Phase-Cancelled Full Text (`128 kb/s MP3`, `1.65–12.4 kHz`)

![](spec_v2_full_text_recovered_128k.png)

### Row-by-Row Uncompressed Zoom Strips (Paper-Slide Left Words Isolated)

![](spec_v2_rows_zoom_128k.png)

*Method:* Averaged `Dog1` (`7716147652441804063`) and `Newest` (`7716235378859969823`) `128 kb/s MP3` mono downmixes (`r = 1.000000` across both the `23.8–26.1 s` paper slide and `26.3–28.8 s` quiet zone; stereo difference `L − R` RMS drops from `0.046` pre-envelope to `0.00001–0.00006` post-`20.3 s`, confirming pure mono envelope audio). Aligned against the averaged Era-1 bare-SFX `128 kb/s MP3` reference (`Transmission-7A-17` `7715532573555903775` + `Cruise-Ship` `7715814694346362126`, `r = 1.000000` against each other, lag = **`+29,266 samples` / `+0.66363 s`**). Complex coherence measured in inter-row frequency gaps (`0.3–1.8`, `3.4–3.95`, `5.45–5.95`, `7.5–8.0`, `9.5–10.05`, `11.6–15.2 kHz`) revealed a pure linear phase slope (`|coh| = 0.79–0.98`, fitted fractional delay **`τ = +4.831 μs` / `+0.2131 samples`**). Subtracting `H(f)·Z_clean` with a cubic-smoothed real gain `G(f)` attenuated the paper-slide SFX by **`-12.84 dB` (`1.0–1.8 kHz`)**, **`-6.01 dB` (`3.45–3.95 kHz`)**, **`-5.35 dB` (`7.55–8.0 kHz`)**, and **`-5.08 dB` (`12.0–14.5 kHz`)**.

---

## 2. Independent Verification Across 3 Era-3 Uploads & Era 2→3 Boundary (`VERIFIED`)

![](spec_v2_three_uploads_128k.png)

Probing `@arcana.aeternum` passively on `2026-12-06T20:22–20:28 UTC` mapped the local `.m4v` files to their direct TikTok URLs and confirmed the exact Era 2 → Era 3 transition window (and a brand-new 46th video posted at `20:21:27 UTC`):

| TikTok Video ID | Upload Timestamp (UTC) | Internal `vid:` | Local Baseline Match | Caption | Era / Audio Spectrogram (`128k MP3`) |
| --- | --- | --- | --- | --- | --- |
| [`7715532573555903775`](https://www.tiktok.com/@arcana.aeternum/video/7715532573555903775) | `2026-12-04` *(36.6 s)* | `v15044gf0000dc9gs6nog65vsle1v8m0` | `ignored/Transmission-7A-17.m4v` | `"Accept or regret. Join to stay updated."` | **Era 1:** Bare SFX (clean reference) |
| [`7715585825198640414`](https://www.tiktok.com/@arcana.aeternum/video/7715585825198640414) | `2026-12-04` *(36.6 s)* | `v15044gf0000dc9jhv7og65jhl98os0g` | *(none)* | `"Accept or Regret."` | **Era 1:** Bare SFX (`r=1.000` vs 7A-17 in envelope) |
| [`7715814694346362126`](https://www.tiktok.com/@arcana.aeternum/video/7715814694346362126) | `2026-12-05T13:42:14Z` *(44.2 s)* | `v15044gf0000dca16sfog65grv781q80` | `ignored/Cruise-Ship.m4v` | `"We Hear You. Follow to accept the invitation check highlight to join."` | **Era 1:** Bare SFX (`r=1.000` vs 7A-17 on slide) |
| [`7715991672982670623`](https://www.tiktok.com/@arcana.aeternum/video/7715991672982670623) | `2026-12-06T01:08:43Z` *(29.5 s)* | `v15044gf0000dcabb2fog65qiri0j3h0` | *(none — new Dec 6 Era-2 clip)* | `"Accept or regret. Follow to accept."` | **Era 2:** Spectrogram v1 wide pyramid (apex `~11.8 kHz`, **0 hidden text** in `11.8–15.5 kHz`) |
| [`7716147652441804063`](https://www.tiktok.com/@arcana.aeternum/video/7716147652441804063) | `2026-12-06T11:14:57Z` *(29.5 s)* | `v15044gf0000dcak3cnog65h1qjsldi0` | `ignored/Dog1.m4v` | `"Seek the sound. Check the highlight to stay updated."` | **Era 3:** Spectrogram v2 (pyramid + 5-line text) |
| [`7716235378859969823`](https://www.tiktok.com/@arcana.aeternum/video/7716235378859969823) | `2026-12-06T16:54:23Z` *(29.5 s)* | `v15044gf0000dcap5ovog65haqe95e0g` | `ignored/Newest.m4v` *(exact SHA-256 on `download`)* | `"Accept or Regret the council is formed. Checkout the highlight and join to stay updated."` | **Era 3:** Spectrogram v2 (`r=1.000000` vs Dog1 in `23.8–28.8 s`) |
| [`7716288732235681038`](https://www.tiktok.com/@arcana.aeternum/video/7716288732235681038) | `2026-12-06T20:21:27Z` *(29.6 s)* | `v15044gf0000dcas7cvog65pnf43f6ag` | *(none — 46th video)* | `"Accept or Regret the choice is yours."` | **Era 3:** Spectrogram v2 (`r=0.997910` vs Dog1 in `26.3–28.8 s`; `r=0.980519` on slide) |

- **Negative check on `0.0–20.3 s` (`VERIFIED`):** Checking `128 kb/s MP3` band energies on `Newest` (`7716235378859969823`) shows normal stereo borrowed-video audio (`L − R` RMS `0.0456`, continuous broadband distribution across `0.2–15.4 kHz`) transitioning sharply to the synthetic mono envelope segment at `~20.3 s` (`L − R` RMS `0.00001`). The `~1.5–11.4 kHz` horizontal noise floor belongs to the creator's inverse-STFT canvas (identical floor ceiling in Era 2 and Era 3).
- **Source-upload ID3 provenance (`VERIFIED`):** TikTok's `music.playUrl` MP3 transcoder (`Lavf58.28.101`) preserves container tags copied from the creator's original uploaded QuickTime file prior to HE-AAC video transcoding. All 7 audited Era 1–3 MP3s carry `major_brand: qt`, `bitrate: 6912000`, and literal JSON `com.apple.quicktime.software: {"publicMode":"1","TEEditor":"2","isFastImport":"1","alpha_split_type":"0","transType":"0","te_is_reencode":"0","source":"5"}` (`"transType":"1"` on `7716288732235681038`), with distinct 32-hex `com.apple.quicktime.copyright` IDs per upload. *(Note: `TEEditor` is treated strictly as an observed QuickTime metadata string indicating consistent mobile export tooling across all three eras.)*

---

## 3. Local Container Check & 5-Tier TikTok Audio Codec Staircase (`VERIFIED`)

### 3.1 Local `.m4v` Container Track Audit (No Alternate Audio Track)

Raw MP4 box inspection and `esds` `AudioSpecificConfig` decoding confirm that local `ignored/Dog1.m4v`, `ignored/Newest.m4v`, and `ignored/Transmission-7A-17.m4v` each contain **exactly 2 `trak` boxes** (`1 smhd` audio, `1 vmhd` video) with **zero alternate audio tracks** and **zero trailing bytes**:

| Local File | Bytes | `trak` / `smhd` / `vmhd` | Audio Frames / Total Bytes | `esds` `avgBitrate` | `AudioSpecificConfig` Hex | Decoded AAC Profile |
| --- | --- | --- | --- | --- | --- | --- |
| `ignored/Dog1.m4v` | `4,064,936` | `2 / 1 / 1` | `639` / `118,789 B` | `32,026 bps` | `eb8a0800` | `AOT=29` (HE-AACv2 / PS+SBR), `sfi=7` (`22,050 Hz` mono core), `ext_sfi=4` (`44,100 Hz`), `ext_aot=2` (AAC-LC) |
| `ignored/Newest.m4v` | `8,893,217` | `2 / 1 / 1` | `639` / `118,789 B` | `32,026 bps` | `eb8a0800` | Identical to above (and byte-identical SHA-256 to `yt-dlp -f download` on `7716235378859969823`) |
| `ignored/Transmission-7A-17.m4v` | `3,993,726` | `2 / 1 / 1` | `791` / `146,936 B` | `32,022 bps` | `eb8a0800` | Identical `HE-AACv2` profile |

### 3.2 `yt-dlp -F` Format Tables & Exact Measured SBR Cutoffs

`yt-dlp 2025.10.22` exposed up to **9 MP4 formats** (`download`, `bytevc1_540p`, `h264_720p`, `bytevc1_720p`, `bytevc1_1080p`, mirrored `-0`/`-1`) plus the TikTok webpage JSON's `music.playUrl` (`original sound`, `128 kb/s MP3`). *(Note: `7716288732235681038`, posted ~1 minute before probing, initially listed 3 formats: `download` and `h264_720p_1234575-{0,1}`.)*

![](spec_v2_codec_tier_comparison.png)

Probing every distinct format tier of `Newest` (`7716235378859969823`) and computing per-band 2D spectrogram correlation (`26.2–28.8 s` quiet zone, lag-aligned) against the `128 kb/s MP3` ground truth quantifies the exact SBR wall for each TikTok delivery tier:

| Tier / Format ID (`7716235378859969823`) | Video | Audio Codec & `esds` `avgBitrate` | `ASC` (`AOT`) | Lag vs `.m4v` | Measured Core Cutoff | `R1` `r` | `R2` `r` | `R3` `r` | `R4` `r` | `R5` `r` | Intact Rows |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `download` *(`Newest.m4v`)* | `576×1024` H.264 | `HE-AACv2`, `32,026 bps` (`32 kb/s`) | `eb8a0800` (`29`, PS) | `0` samp | **`~6.89 kHz`** (`QMF 10`) | `0.950` | `0.961` | `0.713` | `0.440` | `0.360` | R1–R2 (R3 split) |
| `h264_720p_2599904-0` | `720×1280` H.264 | `HE-AACv2`, `64,006 bps` (`64 kb/s`) | `eb8a0800` (`29`, PS) | `-1` samp | **`~8.60 kHz`** | `0.983` | `0.988` | **`0.974`** | `0.650` | `0.545` | R1–R3 (R4 split) |
| `bytevc1_540p_812623-0` | `576×1024` HEVC | `HE-AAC v1`, `64,006 bps` (`64 kb/s`) | `2b920800` (`5`, stereo) | `+2,048` samp | **`~9.65 kHz`** (`QMF 14`) | `0.977` | `0.985` | **`0.965`** | **`0.986`** | `0.774` | R1–R4 |
| `bytevc1_720p_1146586-0` | `720×1280` HEVC | `HE-AAC v1`, `96,009 bps` (`96 kb/s`) | `2b920800` (`5`, stereo) | `+2,048` samp | **`~9.65 kHz`** (`QMF 14`) | `0.991` | `0.993` | **`0.986`** | **`0.993`** | `0.772` | R1–R4 |
| `bytevc1_1080p_1872665-0` | `1080×1920` HEVC | `HE-AAC v1`, `96,009 bps` (`96 kb/s`) | `2b920800` (`5`, stereo) | `+2,048` samp | **`~9.65 kHz`** (`QMF 14`) | `0.991` | `0.993` | **`0.986`** | **`0.993`** | `0.772` | R1–R4 |
| `music.playUrl` *(original sound)* | *(audio only)* | **`MP3`, `128 kb/s`**, `44.1 kHz` stereo | *(ID3/MP3)* | `+8,211` samp | **`~15.5 kHz`** *(no SBR)* | `1.000` | `1.000` | `1.000` | `1.000` | `1.000` | **R1–R5 (ALL)** |

*(Takeaway for future TikTok spectrogram audits: avoid `yt-dlp -f download`, which delivers `32 kb/s HE-AACv2`. Always extract `music.playUrl` (`128 kb/s MP3`, non-SBR) from the webpage JSON and cross-check against `bytevc1_1080p` (`96 kb/s HE-AAC v1`). Note: `7715991672982670623` `bytevc1_1080p` carried `64 kb/s HE-AACv2` `asc=eb8a0800`, showing TikTok varies video-container audio tiers per upload, whereas `music.playUrl` consistently delivered `128 kb/s MP3` on all 7 tested clips.)*

<details>
<summary>Raw <code>yt-dlp -F</code> format output (retrieved 2026-12-06T20:22–20:30 UTC)</summary>

```text
# 7716147652441804063 (Dog1, vid:v15044gf0000dcak3cnog65h1qjsldi0)
download               mp4 unknown    |                https | h264   aac    watermarked
bytevc1_540p_470881-0  mp4 576x1024   |  1.66MiB  470k https | h265   aac
bytevc1_540p_470881-1  mp4 576x1024   |  1.66MiB  470k https | h265   aac
h264_720p_1179598-0    mp4 720x1280   |  4.15MiB 1179k https | h264   aac
h264_720p_1179598-1    mp4 720x1280   |  4.15MiB 1179k https | h264   aac
bytevc1_720p_597849-0  mp4 720x1280   |  2.10MiB  597k https | h265   aac
bytevc1_720p_597849-1  mp4 720x1280   |  2.10MiB  597k https | h265   aac
bytevc1_1080p_832760-0 mp4 1080x1920  |  2.93MiB  832k https | h265   aac
bytevc1_1080p_832760-1 mp4 1080x1920  |  2.93MiB  832k https | h265   aac

# 7716235378859969823 (Newest, vid:v15044gf0000dcap5ovog65haqe95e0g)
download                mp4 unknown    |                https | h264   aac    watermarked
bytevc1_540p_812623-0   mp4 576x1024   |  2.86MiB  812k https | h265   aac
bytevc1_540p_812623-1   mp4 576x1024   |  2.86MiB  812k https | h265   aac
h264_720p_2599904-0     mp4 720x1280   |  9.15MiB 2599k https | h264   aac
h264_720p_2599904-1     mp4 720x1280   |  9.15MiB 2599k https | h264   aac
bytevc1_720p_1146586-0  mp4 720x1280   |  4.04MiB 1146k https | h265   aac
bytevc1_720p_1146586-1  mp4 720x1280   |  4.04MiB 1146k https | h265   aac
bytevc1_1080p_1872665-0 mp4 1080x1920  |  6.59MiB 1872k https | h265   aac
bytevc1_1080p_1872665-1 mp4 1080x1920  |  6.59MiB 1872k https | h265   aac

# 7716288732235681038 (Latest Dec 6 20:21Z, vid:v15044gf0000dcas7cvog65pnf43f6ag)
download            mp4 unknown    |                https | h264   aac    watermarked
h264_720p_1234575-0 mp4 720x1280   |  4.35MiB 1234k https | h264   aac
h264_720p_1234575-1 mp4 720x1280   |  4.35MiB 1234k https | h264   aac

# 7715991672982670623 (Dec 6 01:08Z Era-2, vid:v15044gf0000dcabb2fog65qiri0j3h0)
download                mp4 unknown    |                https | h264   aac    watermarked
bytevc1_540p_559836-0   mp4 576x1024   |  1.97MiB  559k https | h265   aac
bytevc1_540p_559836-1   mp4 576x1024   |  1.97MiB  559k https | h265   aac
h264_720p_1524459-0     mp4 720x1280   |  5.37MiB 1524k https | h264   aac
h264_720p_1524459-1     mp4 720x1280   |  5.37MiB 1524k https | h264   aac
bytevc1_720p_706464-0   mp4 720x1280   |  2.49MiB  706k https | h265   aac
bytevc1_720p_706464-1   mp4 720x1280   |  2.49MiB  706k https | h265   aac
bytevc1_1080p_1072069-0 mp4 1080x1920  |  3.77MiB 1072k https | h265   aac
bytevc1_1080p_1072069-1 mp4 1080x1920  |  3.77MiB 1072k https | h265   aac
```

</details>

---

## 4. Web Quote Search & Community Comparison

- **Published Quote Check (`VERIFIED` negative search result; `2026-12-06T20:21–20:27 UTC`):** Exact-phrase web searches were run for both the partial line (`"vanishes when the subject is authority"`, `"how it vanishes when the subject is authority"`, `"vanishes when the subject is"`) and the full recovered text (`"Curiosity led you beneath the surface"`, `"Curiosity led you beneath the surface" "Strange how it vanishes"`, `"Strange how it vanishes when the subject is authority"`). **Zero exact matches** to any indexed book, poem, film, or aphorism were found — consistent with **original campaign copy** *(status: `UNVERIFIED` regarding any unindexed private draft)*. Unrelated search hits (e.g., Hannah Arendt's *What Is Authority?* and Samuel Beckett's *Molloy* line *"vanishes when the subject is changed"*) are explicitly excluded as non-matches.
- **Comparison with `r/ArcanaAeternum` Dec 6 Spectrogram Posts (`COMMUNITY-REPORTED` context, archived in [`2026-12-06_osint-and-radar`](../2026-12-06_osint-and-radar/README.md)):**
  - `1yeds6s` (`2026-12-06T16:16:08Z`, `https://i.redd.it/py6xt547sy5i1.png`): returned **HTTP 404** when probed at `2026-12-06T20:34Z`.
  - `1yedxam` (`2026-12-06T16:22:04Z`, `https://i.redd.it/yx54lfb9ty5i1.png`, archived locally only in `ignored/swarm-audio/reddit_1yedxam.png`): visual inspection confirms the community screenshot (`neural analog` viewer) also came from a **`32 kb/s HE-AACv2` mobile-bitrate file** with the identical `6.89 kHz` SBR overwrite on Rows 4–5 (unable to read `CURIOSITY LED YOU` or `BENEATH THE SURFACE.`).

---

## 5. File Inventory & SHA-256 Checksums

### Committed Derived Plots (`Evidence/2026-12-06_spectrogram-v2-highrate/`)

All four PNG files were re-encoded via Pillow to strip all `tEXt`, `iTXt`, `zTXt`, `eXIf`, and `tIME` chunks (`meta_chunks = []`).

| File | Bytes | SHA-256 | Description |
| --- | --- | --- | --- |
| [spec_v2_codec_tier_comparison.png](spec_v2_codec_tier_comparison.png) | `5,826,019` | `7a5be70afcf2c0585d6473ab36589d50fa0c7d89f2d1b4c7a7820b306099bc15` | 4-tier codec staircase on `Newest` (`32k HE-AACv2` @ `6.89 kHz`, `64k HE-AACv2` @ `~8.60 kHz`, `96k HE-AAC v1` @ `9.65 kHz`, `128k MP3` @ `~15.5 kHz`) |
| [spec_v2_full_text_recovered_128k.png](spec_v2_full_text_recovered_128k.png) | `2,254,920` | `be841d391c17238b6621dab26f1fe00fc0ca0e5dfe4fa9b1cca564da2dd71180` | Phase-cancelled `128 kb/s MP3` residual (`Dog1`+`Newest` minus `H(f)·[7A-17+Cruise]`), magma + column-equalized grayscale with all 5 verified rows |
| [spec_v2_rows_zoom_128k.png](spec_v2_rows_zoom_128k.png) | `1,040,399` | `982896d1f042ae4e6cada0aaceaec1e04ec75b6b7784a3ba6c110460e79bbe07` | 5 uncompressed row-by-row zoom strips (`24.0–28.88 s`, inter-row gap baseline subtracted) isolating every letter through the paper slide |
| [spec_v2_three_uploads_128k.png](spec_v2_three_uploads_128k.png) | `6,316,112` | `000240259c7cb07b4c4aafe40fd883e3c6a32c3f4b19e1d205a80635112ef6f9` | Full unclipped `20.3–28.88 s` banner (`1.0–16.2 kHz`, showing empty `11.4–15.5 kHz` headroom) + raw `128k MP3` proof across all 3 Dec 6 Era-3 uploads |

### Local Raw Captures Referenced (`ignored/` — Gitignored, Not Committed)

| Local Path *(gitignored)* | Bytes | SHA-256 | Stream / Role |
| --- | --- | --- | --- |
| `ignored/Dog1.m4v` | `4,064,936` | `d3911e92e8279f0a574a826fc91760fb643e62557ae861af0783c663de6e530e` | Baseline Era-3 `32 kb/s HE-AACv2` (`vid:...qjsldi0`) |
| `ignored/Newest.m4v` | `8,893,217` | `838a54be14a35e20480f13dbf567ce5fa416917f0ca9f761b32dac9c59e9495e` | Baseline Era-3 `32 kb/s HE-AACv2` (`vid:...e95e0g`) |
| `ignored/Transmission-7A-17.m4v` | `3,993,726` | `440cf7ef80419b2810d9288015a4415a02968cf4a120aa6c836a9591aef39156` | Baseline Era-1 `32 kb/s HE-AACv2` (`vid:...e1v8m0`) |
| `ignored/Cruise-Ship.m4v` | `9,000,217` | `8d399c461b34e56e67e62e9e21bd2d0252723f01cf2ed99e6dd4ab36091c8e38` | Baseline Era-1 `32 kb/s HE-AACv2` (`vid:...781q80`) |
| `ignored/swarm-audio/7716147652441804063_music.bin` | `473,224` | `9a69eaa8513e0f61fe3652ba07eb64988e04f467532f5ae7dbc0000913a3a675` | `Dog1` `music.playUrl` (`128 kb/s MP3`, ID3v2.4) |
| `ignored/swarm-audio/7716235378859969823_music.bin` | `473,224` | `40248ed56be16cda224a4735be10b6978ef77dcc092a1b79c81d66aef3127e89` | `Newest` `music.playUrl` (`128 kb/s MP3`, ID3v2.4) |
| `ignored/swarm-audio/7716288732235681038_music.bin` | `473,642` | `ea175854ea44b5cd1057cce5d335fe4fae405bae9455c5194a378544b3d006c4` | `Latest` (46th vid) `music.playUrl` (`128 kb/s MP3`, ID3v2.4) |
| `ignored/swarm-audio/7715532573555903775_era1_7a17_music.mp3` | `586,073` | `d2d1ff0ae9487c903ec26572d83831d82e866ccae2608a2c4b059ddad88187c9` | `Transmission-7A-17` `music.playUrl` (`128 kb/s MP3`, clean ref) |
| `ignored/swarm-audio/7715585825198640414_era1_7a17cand_music.mp3` | `586,073` | `e6854556e2c32654d82973c8705d36ed923eaddbb4e17b5a32de144f8b088329` | Dec 4 Era-1 `music.playUrl` (`128 kb/s MP3`) |
| `ignored/swarm-audio/7715814694346362126_era1_cruise_music.mp3` | `707,282` | `b2374a635c032bdaf7f611e6f5f61e754f99cba36114ab163e213ffba877933c` | `Cruise-Ship` `music.playUrl` (`128 kb/s MP3`, clean ref) |
| `ignored/swarm-audio/7715991672982670623_era2_0108_music.mp3` | `473,224` | `1f6ce1f126ac60d5586b3ec48967e277c972060b35653048e8ff94ce750a0de2` | Dec 6 `01:08Z` Era-2 `music.playUrl` (`128 kb/s MP3`) |
| `ignored/swarm-audio/7716235378859969823_download.mp4` | `8,893,217` | `838a54be14a35e20480f13dbf567ce5fa416917f0ca9f761b32dac9c59e9495e` | `Newest` `download` (`32 kb/s HE-AACv2` — exact match to `Newest.m4v`) |
| `ignored/swarm-audio/7716235378859969823_540p.mp4` | `3,000,004` | `60e8ee3b8579f06c0cd580a73712bcd733a6d6ab7d185e6e6a2d3ed346090103` | `Newest` `bytevc1_540p` (`64 kb/s HE-AAC v1`) |
| `ignored/swarm-audio/7716235378859969823_720p.mp4` | `9,598,197` | `ad981610a712cb397176b4a59828226d47e35b5fdab8d052600e84c28dd02094` | `Newest` `h264_720p` (`64 kb/s HE-AACv2`) |
| `ignored/swarm-audio/7716235378859969823_720p_hevc.mp4` | `4,232,909` | `972fc74e384ebd8174caacc1cdf149659a87af014c5d00f5ac39fe2dbed62d33` | `Newest` `bytevc1_720p` (`96 kb/s HE-AAC v1`) |
| `ignored/swarm-audio/7716235378859969823_1080p.mp4` | `6,913,414` | `2f3003cf4ebaf7e0701a8c03099867579bd266c9956042e73ecc84177cbd83e1` | `Newest` `bytevc1_1080p` (`96 kb/s HE-AAC v1`) |
| `ignored/swarm-audio/7716147652441804063_720p.mp4` | `4,354,782` | `f52467c161d3df71b74ad08d838f929f22ae288798ace369335a7d2bab2438c4` | `Dog1` `h264_720p` (`64 kb/s HE-AACv2`) |
| `ignored/swarm-audio/7716288732235681038_720p.mp4` | `4,557,899` | `684cbfaedf4090571f725eae4f83abb8bdb802d98363f2c1f0ab7337cb9c431a` | `Latest` `h264_720p` (`64 kb/s HE-AACv2`) |
| `ignored/swarm-audio/7715991672982670623_1080p.mp4` | `3,957,814` | `561f6438124a8971cac48dd58822d056626c58d7a73cf78b7cb7156012bdcc6f` | Dec 6 `01:08Z` Era-2 `bytevc1_1080p` (`64 kb/s HE-AACv2`) |
| `ignored/swarm-audio/reddit_1yedxam.png` | `1,416,659` | `29544d16c2f7f211dec27ef1217d4be60ef31c6210e568f25129b9cbfe81c2fa` | `r/ArcanaAeternum` `1yedxam` community comparison (`32k` SBR wall) |
