# Aeternum-X

A game is afoot. *Intelligence & persistence reign supreme*

## Description

This repository is a reproducible public investigation log tracking the **Arcana Aeternum** TikTok mystery network (also referred to as **The Society** or **"Accept or Regret"**), which surfaced in late November 2026 and is counting down to **January 1, 2027 at 6:00 PM GMT** (`1:00 PM ET` / `10:00 AM PT`).

The goal is simple: archive claims as they emerge, verify every puzzle and on-chain artifact independently, and determine whether this campaign is a genuine Alternate Reality Game (ARG), a monetized sales funnel dressed in ARG clothing, or a crypto/memecoin play—before the countdown concludes.

> [!NOTE]
> Case files here strictly separate **first-hand verified facts** (reproduced locally or via public APIs/RPC) from **corroborated** and **unverified community reports**. No allegation of fraud is made ahead of evidence; no money, checkout link, or wallet prompt has been observed from the official accounts as of **December 6, 2026**.

## Current Status Snapshot (2026-12-06)

- **Next announced milestone:** **December 15–20, 2026** — *"official Representative of the Society"* appearance (`VERIFIED` via Telegram Post 3)
- **Target event:** January 1, 2027, 6:00 PM GMT *(shifted from 8:00 PM GMT in older posts)*
- **Official hub (`VERIFIED`):** `t.me/aeternumsecret` (*"Aeternum Secret"*, created `2026-12-04` UTC; **`2,087` subscribers** / `2,528` views on Post 1 as of Dec 6 `17:01 UTC`; broadcast-only, exactly `3` visible posts; ⭐ Star reactions `99` total + `1` Star Gift enabled)
- **Verified transmissions:** **Both `7A-14` and `7A-17` are now pixel- and decode-`VERIFIED` first-hand** from raw `@arcana.aeternum` clips (`7A-15` and `7A-16` remain unfound)
- **Gold QR card (`VERIFIED`):** Decoded directly from `Transmission-7A-17.m4v` (`30–36.5 s`, all-zero silence) -> clean `https://t.me/aeternumsecret` (no tracking/ManyChat params)
- **Disavowed claim (`VERIFIED` notice):** Channel warns *"no Initiation on 10 December"* — source copycat account not yet identified
- **Audio spectrograms (`VERIFIED` — 2 distinct versions across 7 audited `@arcana.aeternum` clips):**
  - **Era 1 (Bare SFX, `-98.7 dB` floor):** `7A-14`, `7A-17` (+ silent gold QR), `Cruise-Ship` (mid-video splice)
  - **Era 2 (Spectrogram v1, `-67.1 dB`):** `Dog2` (`vid:v12044gd...dca4m2`) & `Download` (morgue, `"HEAR THE WIND."`) — wide **Eye-of-Providence bricked pyramid** only (`r = 0.9980`). Upper stacked ghosts are `HE-AACv2` SBR QMF replicas (`+5,512.5 Hz`, `+9,646.9 Hz`).
  - **Era 3 (Spectrogram v2, `-70.05 dB` — newest/Dec 6!):** `Dog1` (`...dcak3c`) & `Newest` (`...dcap5o`, tractor clip, `r = 0.9960`) — narrowed **left pyramid** (unobstructed!) paired with a **5-row hidden English quote** on the right (`24.1–28.8 s`). Core AAC confirms bottom lines **`VANISHES WHEN THE / SUBJECT IS AUTHORITY.`** (Row 3 partial `...[H]OW IT`; Rows 1–2 obscured by `32 kb/s HE-AACv2` SBR — needs an `AAC-LC` `128+ kb/s` capture to read cleanly).
- **Unofficial Solana token check:** `Arcana.Aeternum (ARCANA)` at `EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon` is a dormant, unbonded Moonshot launchpad token with `6` holders and `6` lifetime mint transactions (last active `2026-11-30T05:16:42Z`). No evidence connects it to the TikTok operators.

## The Three "Invitation Gates"

| Handle | Latin Gloss | Envelope Color | Role / Status (as of Dec 6, 2026) |
| --- | --- | --- | --- |
| `@arcana.aeternum` | Eternal secrets | Black | Flagship hub (~9,600 followers logged Nov 28); only gate with logged hidden layers so far |
| `@initium.aeternum` | Eternal beginning | Red | Companion gate (<20 followers logged Nov 28); mutually followed by the trio |
| `@codex.aeternum` | Eternal book | Gold | Companion gate (<20 followers logged Nov 28); mutually followed by the trio |

Per community transcripts of the Dec 4 Telegram notice and TikTok story, the network states **only these three TikTok pages are official** and no fourth account exists.

## Case Files

- [Investigation Log & Timeline](Case-File/Investigation-Log.md) — chronological event log, verification ratings, and open leads
- [Clues & Transmissions](Case-File/Clues-And-Transmissions.md) — hidden layers, Base64 `7A-14` / `7A-17` decodes, caption history, Telegram notices, and image provenance (`aras4rt`)
- [Hypotheses & Precedent](Case-File/Hypotheses-And-Precedent.md) — ARG vs. `xiii.sol` (Sol Thirteen) sales-funnel blueprint vs. crypto play, plus false-positive disambiguation
- [On-Chain Audit](Case-File/On-Chain-Audit.md) — reproducible Solana RPC and Jupiter API audit of the `ARCANA` (`EQZn...moon`) token
- [Infrastructure Radar](Case-File/Infrastructure-Radar.md) — passive DNS (`228` domains), authoritative RDAP (`80`), TLS, storefront, and multi-chain token baseline (`0` active external campaign domains as of Dec 6)
- [How The Investigation Works](How-The-Investigation-Works.md) — evidence classification standards, capture workflow, and OPSEC rules

## Repository Layout

```text
Aeternum-X/
  README.md
  How-The-Investigation-Works.md
  Case-File/
    Investigation-Log.md
    Clues-And-Transmissions.md
    Hypotheses-And-Precedent.md
    Infrastructure-Radar.md
    On-Chain-Audit.md
  Evidence/
    README.md
    2026-12-06_telegram-aeternumsecret/
      README.md
      01_posts_2026-12-04.jpg
      02_post_2026-12-06_official-notice.png
      03_full_thread_2026-12-04_to_2026-12-06.jpg
      04_header_subscriber_count.png
      05_channel_info_description.png
    2026-12-06_hear-the-wind-spectrogram/
      README.md
      spec_full.png
      spec_pyramid_closeup.png
      spec_pyramid_denoised.png
      spec_diff_4panel.png
      spec_pyramid_isolated.png
    2026-12-06_three-video-comparison/
      README.md
      t17_b64_averaged_27_29s.png
      t17_qr_card_35s.png
    2026-12-06_transmission-7a-14/
      README.md
      t14_b64_averaged_25_29s.png
      t14_envelope_285s.png
    2026-12-06_spectrogram-v2-hidden-text/
      README.md
      spec_v2_banner_full.png
      spec_v2_text_sbr_anatomy.png
      spec_v2_core_phase_cancelled.png
      spec_v2_pyramid_unobstructed.png
  tools/
    README.md
    decode_transmissions.py
    extract_spectrogram.py
    infra_radar.py
    solana_token_check.py
```

## Quick Reproduction

`decode_transmissions.py` and `solana_token_check.py` use Python 3's standard library only; `extract_spectrogram.py` uses `numpy`, `scipy`, `matplotlib`, and `ffmpeg` (or `imageio-ffmpeg`):

```powershell
python tools\decode_transmissions.py
python tools\solana_token_check.py
python tools\infra_radar.py
python tools\extract_spectrogram.py <path-to-clip.m4v> --out-dir Evidence\2026-12-06_hear-the-wind-spectrogram
```

## Safety Note

- Do **not** pay "initiation fees," scan unvetted QR codes with a primary device, connect personal crypto wallets, or share private keys / seed phrases.
- Before joining any external Telegram channel, set Telegram phone-number visibility to **Nobody**. Broadcast channel admins have no legitimate reason to DM viewers for payments or personal details.
- Never treat third-party memecoins matching an emerging viral handle as official puzzle clues.
- Do **not** publish private personal data (doxxing), private account credentials, or unredacted session material in this repository.
