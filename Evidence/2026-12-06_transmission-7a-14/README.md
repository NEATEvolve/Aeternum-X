# Evidence Drop — `[TRANSMISSION // 7A-14]` Verification (`2026-12-06`)

- **Account watermark:** `@arcana.aeternum` (TikTok)
- **Borrowed footage:** Zack D. Films revolving-door / nightclub-fire 3D short (`D` camera-play logo on lobby wall at `11.0 s`) — the exact *"revolving door clip"* referenced in the Dec 4 community tracker.
- **Chronological position:** Earliest of all four audited `@arcana.aeternum` clips by TikTok internal `vid` (`dc65jk` < `dc9gs6` < `dca16s` < `dca742`).
- **Status:** `VERIFIED` *(upgrades `[TRANSMISSION // 7A-14]` in-video appearance from `CORROBORATED` to `VERIFIED`)*

> [!NOTE]
> The raw source video (`ignored/Transmission-7A-14.m4v`) is kept local and excluded via `.gitignore` to avoid committing reposted third-party Zack D. Films footage. Only original black-envelope Arcana Aeternum graphics are committed here.

## Source File Metadata (Not Committed)

| Field | Value |
| --- | --- |
| **Local filename** | `ignored/Transmission-7A-14.m4v` |
| **Size** | `3,918,535` bytes (`3.74 MiB`) |
| **SHA-256** | `00c7be1f307c7380800dd943328505a2bf42081cc7cc2d93d9d465a8de229b3e` |
| **Container** | ISO BMFF / MP4 (`ftyp` `32` + `moov` `25,908` + `free` `8` + `mdat` `3,892,587`, **`0` trailing bytes**) |
| **TikTok `comment` tag** | `vid:v15044gf0000dc65jkvog65s6cgul1ng` |
| **TikTok `vid_md5` tag** | `db3448b6af820083d5b4010dfa7bb170` |
| **TikTok `aigc_info` tag** | `{"aigc_label_type":0}` |
| **Encoder tag** | `Lavf58.76.100` |
| **Video stream** | H.264 High (`avc1`), `576×1024` (`9:16`), `30.000 fps`, `899` frames (`29.967 s`), `1,006 kb/s` |
| **Audio stream** | `AAC (HE-AACv2)`, `44,100 Hz`, stereo, `32 kb/s`, `29.817 s` (`1,314,940` samples) |

## Committed Assets & SHA-256 Checksums

| File | Bytes | SHA-256 | Description |
| --- | --- | --- | --- |
| [t14_b64_averaged_25_29s.png](t14_b64_averaged_25_29s.png) | `722,076` | `71e2b58b8232bc62b5b6a1786fffd6edc401240adb54f65de7109ce9df7a7159` | 122-frame averaged (`25.5–29.5 s`), gamma-boosted 3× upscale of `[TRANSMISSION // 7A-14]` |
| [t14_envelope_285s.png](t14_envelope_285s.png) | `413,818` | `22bb1e7e34f5b808694fd03ba51d248eb93bcfd9d2dc00e725b5fc7f8db75d5d` | Raw full frame at `28.5 s` showing the `6PM GMT` invitation card and faint centered `7A-14` text |

---

## 1. Pixel-Exact Verification & OCR Root Cause

![](t14_b64_averaged_25_29s.png)

Enters with the same red/white vertical chromatic-glitch fade (`22.0 s`), then settles as low-opacity centered gray text (max raw luma **`45.9 / 255`**, ~`18%` intensity) below the black envelope (`23.0–29.9 s`):

```text
[TRANSMISSION // 7A-14]
UHJvdG9jb2w6IExVQ0lGRVIgaGFzIGJlZW4gaW52b2tlZC4=
// END OF TRANSMISSION
```

- **Length confirmed:** **48 characters**, including the `l` in `IGJl` (`Q08`) omitted by the early Reddit OCR transcript.
- **Why OCR failed on 5 quartets:** The overlay uses a **bold geometric sans-serif font** in which uppercase `I` and lowercase `l` render as visually indistinguishable straight vertical bars — directly explaining all five `I`/`l`/`|` substitutions plus the dropped `l` documented in `tools/decode_transmissions.py`.
- **Layout evolution (`7A-14` vs. `7A-17`):** `7A-14` is **center-aligned** and closes with plaintext `// END OF TRANSMISSION`; later `7A-17` switches to **left-aligned** and closes with Base64 `Status: TRANSMISSION COMPLETE`.
- **Decoded UTF-8 (`tools/decode_transmissions.py`):** `Protocol: LUCIFER has been invoked.`

---

## 2. Invitation Card & Masked-Figure Overlay Check

![](t14_envelope_285s.png)

- **Invitation card (`26.0–29.9 s`):** Already uses the typewriter template and **`JANUARY 1ST, 6PM GMT`** (not the earlier gold-script `8PM GMT` variant). No QR outro card is appended.
- **Debunking *"behind the glass of the side door"*:** At `05–09 s`, the revolving-door video displays the **exact same static seated gold-masked portrait** pinned at top-center coordinates seen in `Transmission-7A-17.m4v`, `Cruise-Ship.m4v`, and `Download.m4v`. At `07.0 s`, the portrait's left-shoulder candelabra reflection dots spill straight across the opaque gray metal door frame—confirming it is the fixed translucent overlay, not custom compositing inside the lobby glass.

---

## 3. Audio Check — Bare Template SFX (No Spectrogram)

- Pure-mono splice at `21.0–29.8 s` (`diff_rms = 0.0000` vs. `0.015–0.059` stereo in `0–20 s`).
- Aligns to `Transmission-7A-17.m4v`'s bare envelope SFX (`lag = +0.04565 s`, correlation **`0.89005`** over `8.0 s`; spectral median difference `+0.18 dB`).
- **Quantitative `1.5–5.5 kHz` quiet right-wing PSD check (`1.0 s` window) across all 4 audited clips:**

| Clip | Window (s) | Mean PSD (dB) | Max PSD (dB) | Spectrogram? |
| --- | --- | --- | --- | --- |
| `Transmission-7A-14.m4v` (`...dc65jk`) | `27.4–28.4` | **`-98.74`** | `-91.81` | **No** (bare SFX) |
| `Transmission-7A-17.m4v` (`...dc9gs6`) | `27.45–28.45` | **`-98.66`** | `-92.21` | **No** (bare SFX) |
| `Cruise-Ship.m4v` (`...dca16s`) | `27.45–28.45` | **`-98.66`** | `-92.21` | **No** (bare SFX) |
| `Download.m4v` (`...dca742`) | `26.8–27.8` | **`-67.12`** | **`-59.93`** | **Yes** (`+31.6 dB` above bare floor) |
