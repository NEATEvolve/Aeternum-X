# How The Investigation Works

Every claim added to `Aeternum-X` should state what was observed, where it came from, what transform or query was run, and whether another reader can reproduce it from scratch.

## Evidence Classification Tags

Every entry in `Case-File/` carries one of four verification statuses:

| Tag | Meaning |
| --- | --- |
| `VERIFIED` | Reproduced first-hand by running deterministic code (e.g., Base64 decode), querying an authoritative public API/RPC, or inspecting an archived raw capture with a recorded hash. |
| `CORROBORATED` | Reported consistently across multiple independent public community sources (e.g., `r/ArcanaAeternum`, `r/ARG`, and the public community tracker doc), though the raw TikTok/Telegram artifact is not yet locally archived. |
| `COMMUNITY-REPORTED` | Logged by a single public community contributor or secondary summary; treat as a working lead until independently captured. |
| `UNVERIFIED` | Referenced in comments or hints (e.g., an audio spectrogram or direct message) without an archived raw file, screenshot, or reproducible extraction. |

## Adding a New Clue Drop

1. **Preserve the raw artifact** in [`Evidence/<Category>/<Topic>/`](Evidence/README.md) (`Transmissions/`, `Spectrograms/`, `Accounts/`, `Provenance/`, or `OSINT-And-Radar/<YYYY-MM-DD>/`; keep large or reposted clips locally under `ignored/`) and record its SHA-256 checksum, source account, upload timestamp (UTC), and exact caption text.
2. **Capture edits, not just uploads.** The operators are actively modifying video captions after posting (`We Hear You.` -> `HEAR THE WIND.`, `8PM GMT` -> `6PM GMT`). Record both prior and updated text with dates.
3. **Avoid OCR blind spots.** On overlaid video text, vertical-stroke characters (`I`, `l`, `|`, `1`) frequently corrupt Base64 strings. Always attach a frame crop or note exact character corrections.
4. **Automate transforms in `tools/`.** Any decoding, spectral extraction, QR decode, or on-chain check belongs in a deterministic script under `tools/` with its expected output noted in the case file.
5. **Distinguish official from fake accounts.** Per the Dec 4 notice, the three recognized gates follow each other (`@arcana.aeternum`, `@initium.aeternum`, `@codex.aeternum`). Do not fold copycat handles or third-party tokens into official lore without mutual verification.

## Public Archive & Safety Rules

- **No financial speculation or endorsement:** On-chain tokens are documented strictly for forensic verification and scam-disambiguation.
- **No doxxing or harassment:** Third-party creators whose artwork or clips were reposted without credit (e.g., `aras4rt`, `Zack D. Films`) are treated as uninvolved source creators unless verified evidence proves otherwise.
- **Hard stops:** Any paywall, Whop/course checkout, wallet-draining prompt, ID check, or unsolicited DM requesting money should be documented as a screenshot/log entry and **never paid or submitted**.
- **Keep `/ignored/` local:** Raw preliminary notes and private scratch files stay in `ignored/` (excluded via `.gitignore`).
