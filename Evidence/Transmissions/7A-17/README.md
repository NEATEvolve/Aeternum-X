# Evidence Drop — Three-Video Template, `7A-17` & Gold QR Audit (`2026-12-06`)

*Scope note: This directory (`Evidence/Transmissions/7A-17/`) holds the pixel-verified `[TRANSMISSION // 7A-17]` crop, the standalone gold QR outro card (`https://t.me/aeternumsecret`), and the three-video template baseline matrix comparing `Transmission-7A-17.m4v`, `Cruise-Ship.m4v`, and `Download.m4v`.*

Comparative forensic analysis of three downloaded `@arcana.aeternum` TikTok uploads (ordered chronologically by ByteDance internal `vid` tag):

1. `ignored/Transmission-7A-17.m4v` (`vid:v15044gf0000dc9gs6nog65vsle1v8m0`) — Ostrich-egg drilling short
2. `ignored/Cruise-Ship.m4v` (`vid:v15044gf0000dca16sfog65grv781q80`) — Cruise-ship sinking short (Dec 5, `44.14 s`)
3. `ignored/Download.m4v` (`vid:v15044gf0000dca742fog65mpe2lrt50`) — Hospital morgue short (`"HEAR THE WIND."`)

> [!NOTE]
> All three raw `.m4v` files are kept local inside `ignored/` (excluded via `.gitignore`) because each opens with a reposted third-party **Zack D. Films** animation. Only original, non-third-party Arcana Aeternum graphics (`[TRANSMISSION // 7A-17]` crop and the standalone gold QR card) are committed here.

## Source File Matrix (Not Committed)

| Clip | Local Name | Bytes | SHA-256 | Duration | TikTok `vid` | TikTok `vid_md5` | Borrowed Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `Transmission-7A-17.m4v` | `3,993,726` | `440cf7ef80419b2810d9288015a4415a02968cf4a120aa6c836a9591aef39156` | `36.57 s` (`36.41 s` audio) | `v15044gf0000dc9gs6nog65vsle1v8m0` | `e8b8a0654070287c5838592d7413c43d` | Zack D. Films (`ZACK D. FILMS` shirt) |
| 2 | `Cruise-Ship.m4v` | `9,000,217` | `8d399c461b34e56e67e62e9e21bd2d0252723f01cf2ed99e6dd4ab36091c8e38` | `44.14 s` (`43.98 s` audio) | `v15044gf0000dca16sfog65grv781q80` | `cd003d465aea88cb6bc72ea89d8b1f36` | Zack D. Films (`ZACK D. CRUISE` hull) |
| 3 | `Download.m4v` | `2,831,986` | `23179469a23dd7a4f4974988e666209db0d3d0f9494873923d001d10ec436ffe` | `29.53 s` (`29.35 s` audio) | `v15044gf0000dca742fog65mpe2lrt50` | `de1ee1ae3997fb5c3020023e397393e9` | Zack D. Films (`ZACK D. HOSPITAL` sign) |

All three share identical stream profiles (`576×1024`, `30.000 fps`, H.264 High; `AAC HE-AACv2` `44.1 kHz` stereo `32 kb/s`; `ftyp`/`moov`/`free`/`mdat` with **`0` trailing bytes** and only standard TikTok `moov` tags: `aigc_info={"aigc_label_type":0}`, `comment`, `vid_md5`, `encoder=Lavf58.76.100`).

## Feature Comparison Matrix (`VERIFIED`)

| Feature | `Transmission-7A-17.m4v` *(oldest)* | `Cruise-Ship.m4v` *(Dec 5)* | `Download.m4v` *("HEAR THE WIND.")* |
| --- | --- | --- | --- |
| **Static gold-masked figure overlay** | Yes (`~5–9 s`, fixed center-top, foreground cutout) | Yes (`~5–9 s`, fixed center-top, foreground cutout) | Yes (`~3–9 s`, fixed center-top) |
| **Black envelope placement** | End (`20.7–30.0 s`) | **Mid-video** (`20.7–29.5 s`); repeats `"grabbed the radio / and talked"` at `30–31 s` | End (`20.0–29.5 s`) |
| **Pure-mono envelope SFX (`diff_rms = 0.0000`)** | Yes (`21.0–30.0 s`) | Yes (`21.0–29.0 s`) | Yes (`20.0–29.35 s`) |
| **Audio pyramid spectrogram** | **No** (bare envelope SFX) | **No** (bare envelope SFX) | **Yes** (`20.7–28.5 s`, Eye-of-Providence pyramid) |
| **On-screen Base64 transmission** | **Yes** (`[TRANSMISSION // 7A-17]`, `22–29 s`) | **No** (`197`-frame avg `max = 2.61/255`) | **No** (`106`-frame avg `max = 1.65/255`) |
| **Gold QR outro card** | **Yes** (`30.0–36.5 s`, all-zero audio) | **No** | **No** |

## Committed Assets & SHA-256 Checksums

| File | Bytes | SHA-256 | Description |
| --- | --- | --- | --- |
| [t17_b64_averaged_27_29s.png](t17_b64_averaged_27_29s.png) | `377,404` | `8edbb8c09e0805c1e215c3597354a68122a70511b56cf78af7d1cf3d738e2ad6` | 62-frame averaged, contrast-boosted 2× upscale of `[TRANSMISSION // 7A-17]` (`27–29 s`) |
| [t17_qr_card_35s.png](t17_qr_card_35s.png) | `374,783` | `46a3db520afddab593c7f024d857820f62953a9ca6ade47fc5c0a78633b9aa45` | Raw standalone gold QR outro card from `Transmission-7A-17.m4v` (`t = 35.0 s`) |

---

## 1. First-Hand Verification of `[TRANSMISSION // 7A-17]`

![](t17_b64_averaged_27_29s.png)

In `Transmission-7A-17.m4v`, the text enters with a red/white vertical glitch fade (`22–23 s`) and settles cleanly below the envelope (`24–29 s`). Reading the 62-frame averaged crop confirms every character verbatim against `tools/decode_transmissions.py`:

```text
[TRANSMISSION // 7A-17]
UGF5bG9hZC0xOiBRdWVzdGlvbiBldmVyeXRoaW5nLg==
UGF5bG9hZC0yOiBUaGUgdHJ1dGggYmVnaW5zIHdoZXJlIHJlYWxpdHkgZW5kcy4=
U3RhdHVzOiBUUkFOU01JU1NJT04gQ09NUExFVEU=
```

Decoded UTF-8:
- `Payload-1: Question everything.`
- `Payload-2: The truth begins where reality ends.`
- `Status: TRANSMISSION COMPLETE`

---

## 2. First-Hand Verification of the Gold QR Outro Card (`30.0–36.5 s`)

![](t17_qr_card_35s.png)

- **Emblem:** Metallic gold pyramid framed by a gold laurel wreath — identical to `t.me/aeternumsecret`'s Telegram avatar.
- **QR payload (`cv2.QRCodeDetector`):** **`https://t.me/aeternumsecret`** (clean direct link; no UTM tags, redirect shorteners, or ManyChat ref parameters).
- **Audio tail (`30.2–36.4 s`):** `273,936` samples, **`max_abs = 0.00000000`**, **`rms = 0.00000000`** — exact digital silence (no sub-audible signal).
- **Verbatim on-screen text** *(note lack of Oxford comma after `announcements` and no trailing period on the last line)*:
  ```text
  SCAN THE QR CODE TO ENTER
  THE AETERNUM CHANNEL.

  Or join directly:
  https://t.me/aeternumsecret
  —
  The Aeternum Channel is the only official source
  for Society transmissions, announcements and
  upcoming events.

  All official communications originate from this channel
  ```

---

## 3. Reusable Editor Template & Clean Audio Subtraction Proof

- **Identical bare envelope SFX:** Across `21.0–29.2 s`, `Cruise-Ship.m4v` and `Transmission-7A-17.m4v` have a **zero-lag waveform correlation of `0.998852`** — the exact same template clip placed at the exact same timestamp (`21.0 s`, differing slightly only due to independent `32 kb/s` `HE-AACv2` encoding).
- **Identical masked-figure asset:** All three clips overlay the **same static portrait** — a figure seated in a leather armchair, wearing a dark suit, black gloves on the armrests, white shirt, crimson red tie, and smooth gold full-face mask (candelabra on the left) — pinned at the same top-center coordinates around **`~3–9 s`** with foreground subject auto-cutout (e.g., captain in white / artist's arm and hair cut sharply over the figure).
- **Clean differential spectrogram isolation:** Subtracting `Transmission-7A-17.m4v`'s bare envelope track (`clean_start = 20.66361 s`, `lag = +0.66361 s`, `corr = 0.784414`, `alpha = 0.9412` over `20.0–28.9 s`) from `Download.m4v` removes the `23.6–26.2 s` paper-slide SFX and confirms the isolated pyramid spectrogram hides **no text, digits, or secondary message** inside the eye. See [the isolated plots in `Evidence/Spectrograms/v1-Pyramid/`](../../Spectrograms/v1-Pyramid/README.md).
