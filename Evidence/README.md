# Evidence Archive

Store verified, lightweight evidence artifacts here (screenshots, frame crops, extracted QR codes, spectrogram PNGs, JSON API snapshots) organized by date or drop:

```text
Evidence/
  2026-12-05_cruise-ship/
    README.md          # Source handle, UTC capture time, caption text, SHA-256 hashes
    spectrogram.png
```

## Notes

- Keep raw third-party reposted `.mp4` videos or very large files (>25 MB) out of Git history (store them locally in `ignored/` and record their SHA-256 hashes in the drop's `README.md`).
- Strip any personal phone numbers, account cookies, or DM sender info before committing screenshots.
