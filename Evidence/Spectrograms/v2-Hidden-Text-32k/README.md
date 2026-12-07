# Evidence Drop — Spectrogram v2: Unobstructed Pyramid + Hidden Text (`2026-12-06`)

Auditing two dog uploads (`Dog1.m4v`, `Dog2.m4v`) and today's newest `@arcana.aeternum` clip (`Newest.m4v`, Dec 6) reveals a **brand-new second spectrogram ("Spectrogram v2")** containing **multi-line hidden English text** beside a narrowed, unobstructed Eye-of-Providence pyramid — establishing a clean **three-era timeline across all `7` audited uploads**.

> [!NOTE]
> All raw `.m4v` files remain local inside `ignored/` (excluded via `.gitignore`). Only derived scientific spectrogram plots are committed here.

## Complete 7-Video Evolution (`@arcana.aeternum`, sorted by TikTok `vid`)

| # | Local File *(ignored)* | TikTok `vid` | Duration | SHA-256 *(prefix)* | Era / Audio Template | Quiet-Wing PSD (`1.5–5.5 kHz`) | Other Clues |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `Transmission-7A-14.m4v` | `v15044gf0000dc65jkvog65s6cgul1ng` | `29.98 s` | `00c7be1f...` | **Era 1:** Bare SFX | `-98.74 dB` | Centered `[TRANSMISSION // 7A-14]` |
| 2 | `Transmission-7A-17.m4v` | `v15044gf0000dc9gs6nog65vsle1v8m0` | `36.57 s` | `440cf7ef...` | **Era 1:** Bare SFX | `-98.66 dB` | Left-aligned `[TRANSMISSION // 7A-17]` + silent gold QR card (`https://t.me/aeternumsecret`) |
| 3 | `Cruise-Ship.m4v` *(Dec 5)* | `v15044gf0000dca16sfog65grv781q80` | `44.14 s` | `8d399c46...` | **Era 1:** Bare SFX (`r=0.9989` vs #2) | `-98.66 dB` | Mid-video splice (`20.7–29.5 s`) |
| 4 | **`Dog2.m4v`** *(dog / wheelchair)* | **`v12044gd0000dca4m2vog65slqb87scg`** *(different ingest shard `v12044gd`)* | `29.53 s` | `3fd008f5...` | **Era 2: Spectrogram v1** (wide pyramid, `r=0.9980` vs #5) | **`-67.17 dB`** | No Base64 text (`max=3.06/255`) |
| 5 | `Download.m4v` *(morgue, `"HEAR THE WIND."`)* | `v15044gf0000dca742fog65mpe2lrt50` | `29.53 s` | `23179469...` | **Era 2: Spectrogram v1** (wide pyramid) | **`-67.12 dB`** | No Base64 text (`max=1.65/255`) |
| 6 | **`Dog1.m4v`** *(puppy / prosthetics)* | `v15044gf0000dcak3cnog65h1qjsldi0` | `29.53 s` | `d3911e92...` | **Era 3: Spectrogram v2** (left pyramid + **hidden text**) | **`-70.05 dB`** | No Base64 text (`max=2.02/255`) |
| 7 | **`Newest.m4v`** *(tractor / rope, Dec 6)* | `v15044gf0000dcap5ovog65haqe95e0g` | `29.53 s` | `838a54be...` | **Era 3: Spectrogram v2** (`r=0.9960` vs #6) | **`-70.05 dB`** | No Base64 text (`max=2.14/255`) |

*(All `7` videos share the same `576×1024`, `30 fps`, `HE-AACv2 32 kb/s` stream profile, `0` trailing MP4 bytes, clean `moov` tags, and the **same static seated gold-masked portrait** overlaid at fixed center-top around `3–9 s` via `Screen`/additive blend — in `Newest.m4v` at `07–09 s`, the forehead glint, red tie, and candelabra dots visibly blend directly across the character's dark shirt and arm.)*

### New Source File Checksums (Not Committed)

| Local Name | Bytes | SHA-256 | TikTok `vid_md5` | Borrowed Short |
| --- | --- | --- | --- | --- |
| `ignored/Dog1.m4v` | `4,064,936` | `d3911e92e8279f0a574a826fc91760fb643e62557ae861af0783c663de6e530e` | `f93fb83e448326a9f5f0abd9c2c9e938` | Puppy chewing shoe / prosthetics (`ZACK D. FILMS` shirt at `10 s`) |
| `ignored/Dog2.m4v` | `3,989,232` | `3fd008f54edd66ef2e5ffd6ec12bc027e78ab527c7eeb60f7f40399a03cc350e` | `9562a60836d0775c0f8b48daeae78d3a` | Dog hit by car / wheelchair / walks on two legs |
| `ignored/Newest.m4v` | `8,893,217` | `838a54be14a35e20480f13dbf567ce5fa416917f0ca9f761b32dac9c59e9495e` | `8254db41c444d047ac1288e0152d0601` | Tractor stuck in mud rope-and-sack trick *(no visible logo)* |

## Committed Plots & SHA-256 Checksums

| File | Bytes | SHA-256 | Description |
| --- | --- | --- | --- |
| [spec_v2_banner_full.png](spec_v2_banner_full.png) | `3,419,500` | `56598d1c5d7f6d995be0ae7a061020242a76e1d3f2c624852faa09f98f95eed9` | Full unclipped `20.3–29.3 s` banner (`Dog1`+`Newest` average, raw / spectral ratio / col-norm) |
| [spec_v2_text_sbr_anatomy.png](spec_v2_text_sbr_anatomy.png) | `617,161` | `56d522dfb6b02af573722a827cb8c00ae964d885d056f62857e7ba665fdec21f` | Annotated `24.0–28.9 s` text block marking `+2,024 Hz` row spacing vs. `6.89 kHz` SBR wall |
| [spec_v2_core_phase_cancelled.png](spec_v2_core_phase_cancelled.png) | `1,492,814` | `49c8c0e7bb3aea50116792ce0abfbe1891cd5f84be3d63679740d518a3fa235d` | Per-bin complex-STFT phase-cancelled core AAC band (`1.7–7.5 kHz`) + `+5,512.5 Hz` SBR residual test |
| [spec_v2_pyramid_unobstructed.png](spec_v2_pyramid_unobstructed.png) | `504,165` | `ec14893c8e95d28cb63aa91c1f8f8d5681229ffbebbddb0e6c09d10a119b72fe` | Narrowed left Eye-of-Providence pyramid (`20.3–24.0 s`) completely free of paper-slide SFX |

---

## 1. Full Unclipped Banner (`20.3–29.3 s`, `Dog1` + `Newest` Average)

![](spec_v2_banner_full.png)

Because `Dog1.m4v` and `Newest.m4v` share an identical envelope audio track (**`r = 0.995959` zero-lag correlation** across `20.3–29.3 s`), they were averaged and aligned against `Transmission-7A-17.m4v`'s bare SFX (`lag = +29,265 samples / +0.66361 s`, `alpha = 0.9436`).

- **Left side (`20.4–23.8 s`):** The same 3-tier bricked **Eye-of-Providence pyramid** compressed horizontally into `3.4 s` — now **100% outside the `23.6–26.2 s` paper-slide SFX** (see [spec_v2_pyramid_unobstructed.png](spec_v2_pyramid_unobstructed.png), clearly showing curved eyelids, circular iris, and vertical pupil center).
- **Right side (`24.1–28.8 s`):** Bold all-caps English text spaced every **`~2,024 Hz`** (`1,055 Hz` character height per row).

## 2. Verified vs. SBR-Obscured Text Reading

![](spec_v2_text_sbr_anatomy.png)

TikTok delivered both downloads as **`32 kb/s HE-AACv2`**, whose Spectral Band Replication (SBR) cuts off true core-AAC glyphs at **`~6.89 kHz`** and replaces fine upper-band spectral structure with **`+8 QMF` (`+5,512.50 Hz`)** transposed copies (`1D profile corr = +0.7993`, `2D corr = +0.6588`), scaled by coarse `689 Hz` QMF energy envelopes.

| Row | Frequency Band (Hz) | Status in `32 kb/s HE-AACv2` | Reading |
| --- | --- | --- | --- |
| **Row 5** *(top)* | `~10,250 – 11,305` | **OBSCURED BY SBR** *(real energy present: `-76.5 dB`, excess above `10.85 kHz`)* | Fine glyphs overwritten by `+5,512.5 Hz` copy of Row 2 (`VANISHES WHEN THE`) |
| **Row 4** | `~8,226 – 9,281` | **OBSCURED BY SBR** *(real energy present: `-71.2 dB`, excess at `9–10 kHz`, `28.0–28.35 s`)* | Fine glyphs overwritten by `+5,512.5 Hz` copy of Row 1 (`SUBJECT IS AUTHORITY.`) |
| **Row 3** | `~6,202 – 7,300` | **PARTIAL** *(split across `6.89 kHz` SBR wall; left word inside paper slide)* | `[~7–8 chars] [H]OW IT` *(tentative — bottom core-AAC feet end at `27.25 s`)* |
| **Row 2** | `4,177 – 5,233` | **`VERIFIED`** *(core AAC, phase-cancelled)* | **`VANISHES WHEN THE`** |
| **Row 1** *(bottom)* | `2,153 – 3,208` | **`VERIFIED`** *(core AAC, phase-cancelled)* | **`SUBJECT IS AUTHORITY.`** *(includes trailing period at `28.65 s`)* |

*(See [spec_v2_core_phase_cancelled.png](spec_v2_core_phase_cancelled.png) for the per-bin complex-STFT phase-cancelled core band.)*

> [!IMPORTANT]
> **How to recover Rows 3–5 completely:** The top two lines are physically overwritten by `32 kb/s HE-AACv2` SBR in these mobile-bitrate `.m4v` files — **no DSP filter can invert lost SBR fine phase/texture**. Pulling a **higher-bitrate `AAC-LC` (`128+ kb/s`)** desktop/web stream of either `Dog1` or `Newest` (which skips SBR and preserves true audio up to `~16–20 kHz`) will expose all 5 lines cleanly.

### Unobstructed Left Pyramid (`20.3–24.0 s`)

![](spec_v2_pyramid_unobstructed.png)
