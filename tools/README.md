# Tools

Zero-dependency Python 3 reproducibility helpers supporting the `Case-File/` writeups.

## `decode_transmissions.py`

Reproduces:
- Quartet-by-quartet OCR audit of `TRANSMISSION // 7A-14` (`47`-char Reddit OCR transcript vs. `48`-char corrected Base64)
- Exhaustive `2^9 = 512` geometric sans-serif `I`/`l` ambiguity uniqueness audit for wrapped 3-line `TRANSMISSION // 7A-15` (`32 + 32 + 56 = 120` chars -> `88` B UTF-8; positions `48` and `56` mathematically forced to `I`)
- Exhaustive `2^3 = 8` `{I, l}` and `3^3 = 27` `{I, l, 1}` ambiguity uniqueness audit for single-line `TRANSMISSION // 7A-16` (`48` chars -> `34` B UTF-8, `"Protocol: Azrael has been invoked."`; position `12` mathematically forced to `I`)
- Strict Base64 decode + round-trip check for the complete `TRANSMISSION // 7A-14`, `7A-15`, `7A-16`, and `7A-17` quartet
- Strict ITU-R M.1677-1 optical Morse decode + round-trip check for `@core.aeternum`'s `REPRESENTATIVE TRANSMISSION•001` dual red-LED channels:
  - Channel 1 (Bottom-Left): `THE LIGHT BRINGER SHALL BRING THE SPARK`
  - Channel 2 (Top-Right, ×2 repeat): `CODENAME AZRAEL`
- Raw hex-to-ASCII inspection for transmission IDs `7A-14` through `7A-17`

Run from the repository root:

```powershell
python tools\decode_transmissions.py
```

## `solana_token_check.py`

Read-only public API check for the unofficial `Arcana.Aeternum (ARCANA)` Solana token (`EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon`) and companion handles:
- Solana mainnet RPC (`getAccountInfo` parsed mint fields + `getSignaturesForAddress`)
- Jupiter Lite API (`tokens/v2/search`)
- DexScreener latest token pairs endpoint

Run from the repository root:

```powershell
python tools\solana_token_check.py
```

Pass `--mint <address>` to inspect a different Solana token mint, or `--no-companion` to skip the companion handle search. If `certifi` is installed, the script uses its CA bundle automatically for strict TLS verification on Windows hosts missing OpenSSL root updates.

## `extract_spectrogram.py`

Extracts uncompressed PCM audio from a TikTok video clip via `ffmpeg` (on `PATH`, via `--ffmpeg`, or bundled `imageio-ffmpeg`), checks for stereo-difference (`L - R`) mono splices, renders full/zoomed/broadband-subtracted spectrograms, and verifies `HE-AACv2` SBR QMF replica frequency shifts (`44,100 / 64 = 689.0625 Hz` per band).

Run from the repository root:

```powershell
python tools\extract_spectrogram.py ignored\Download.m4v --out-dir Evidence\Spectrograms\v1-Pyramid
```

Pass `--subtract-clean <bare_envelope_clip>` to cross-correlate, align, and subtract a clean envelope-SFX clip (such as `Transmission-7A-17.m4v` or `Cruise-Ship.m4v`), outputting `spec_diff_4panel.png` and `spec_pyramid_isolated.png` with the `23.6–26.2 s` paper-slide noise removed:

```powershell
python tools\extract_spectrogram.py ignored\Download.m4v --subtract-clean ignored\Transmission-7A-17.m4v --out-dir Evidence\Spectrograms\v1-Pyramid
```

Python dependencies:

```text
numpy
scipy
matplotlib
imageio-ffmpeg   # optional if ffmpeg is already on PATH
```

## `infra_radar.py`

Read-only passive infrastructure scanner built on Python 3's standard library (uses `certifi` automatically if installed for strict TLS verification):
- Resolves `228` candidate campaign domains (`19` bases × `12` TLDs) via public DNS
- Inspects TLS certificate validity (`notBefore`/`notAfter`), issuer, and SANs on live hits
- Queries authoritative TLD RDAP servers directly (`.com`, `.net`, `.org`, `.io`, `.xyz`) to flag any newly registered domains
- Scans DexScreener (multi-chain) and Jupiter Lite API (Solana, paced with 429 retry backoff)
- Optionally queries `crt.sh` Certificate Transparency wildcard logs (`--crtsh`)

Run from the repository root:

```powershell
python tools\infra_radar.py
python tools\infra_radar.py --crtsh
```
