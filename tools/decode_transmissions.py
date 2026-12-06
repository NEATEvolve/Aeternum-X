#!/usr/bin/env python3
"""Verify Base64 transmissions and OCR discrepancies for Arcana Aeternum."""

from __future__ import annotations

import base64
import sys

RAW_OCR_7A14 = "UHJvdG9jb2w6lExVQ0|GRVlgaGFz|GJZW4gaW52b2tIZC4="
CLEAN_7A14 = "UHJvdG9jb2w6IExVQ0lGRVIgaGFzIGJlZW4gaW52b2tlZC4="

# Manual aligned slices showing where the single dropped 'l' occurs in Q8.
ALIGNED_RAW_QUARTETS = [
    "UHJv",
    "dG9j",
    "b2w6",
    "lExV",
    "Q0|G",
    "RVlg",
    "aGFz",
    "|GJ",  # missing trailing 'l' from IGJl
    "ZW4g",
    "aW52",
    "b2tI",
    "ZC4=",
]

TRANSMISSIONS = [
    (
        "TRANSMISSION // 7A-14",
        [
            ("line-1", CLEAN_7A14, "Protocol: LUCIFER has been invoked."),
        ],
    ),
    (
        "TRANSMISSION // 7A-17",
        [
            (
                "line-1",
                "UGF5bG9hZC0xOiBRdWVzdGlvbiBldmVyeXRoaW5nLg==",
                "Payload-1: Question everything.",
            ),
            (
                "line-2",
                "UGF5bG9hZC0yOiBUaGUgdHJ1dGggYmVnaW5zIHdoZXJlIHJlYWxpdHkgZW5kcy4=",
                "Payload-2: The truth begins where reality ends.",
            ),
            (
                "line-3",
                "U3RhdHVzOiBUUkFOU01JU1NJT04gQ09NUExFVEU=",
                "Status: TRANSMISSION COMPLETE",
            ),
        ],
    ),
]


def audit_7a14_ocr() -> None:
    joined = "".join(ALIGNED_RAW_QUARTETS)
    assert joined == RAW_OCR_7A14, f"Alignment mismatch: {joined!r} != {RAW_OCR_7A14!r}"
    clean_quartets = [CLEAN_7A14[i : i + 4] for i in range(0, len(CLEAN_7A14), 4)]
    assert len(clean_quartets) == len(ALIGNED_RAW_QUARTETS) == 12

    print("=== TRANSMISSION // 7A-14 OCR QUARTET AUDIT ===")
    print(f"raw_ocr   (len={len(RAW_OCR_7A14)}): {RAW_OCR_7A14}")
    print(f"corrected (len={len(CLEAN_7A14)}): {CLEAN_7A14}")
    print()

    substitutions = 0
    omissions = 0
    changed_quartets = 0

    for idx, (raw_q, clean_q) in enumerate(zip(ALIGNED_RAW_QUARTETS, clean_quartets), start=1):
        decoded = base64.b64decode(clean_q, validate=True).decode("ascii")
        if raw_q == clean_q:
            note = "OK"
        else:
            changed_quartets += 1
            diffs = []
            for pos in range(len(clean_q)):
                if pos >= len(raw_q):
                    omissions += 1
                    diffs.append(f"missing {clean_q[pos]!r}")
                elif raw_q[pos] != clean_q[pos]:
                    substitutions += 1
                    diffs.append(f"{raw_q[pos]!r}->{clean_q[pos]!r}")
            note = ", ".join(diffs)
        print(f"  Q{idx:02d}  raw={raw_q:<4}  clean={clean_q:<4}  text={decoded!r:<6}  {note}")

    print()
    print(
        f"summary: {changed_quartets}/12 quartets affected "
        f"({substitutions} glyph substitutions, {omissions} omitted char)"
    )
    print()


def verify_transmissions() -> bool:
    ok = True
    print("=== VERIFIED BASE64 TRANSMISSIONS ===")
    for name, lines in TRANSMISSIONS:
        print(f"\n[{name}]")
        for label, payload, expected in lines:
            decoded = base64.b64decode(payload, validate=True).decode("utf-8")
            reencoded = base64.b64encode(decoded.encode("utf-8")).decode("ascii")
            roundtrip = reencoded == payload
            matched = decoded == expected
            if not (roundtrip and matched):
                ok = False
            print(f"  {label}: len={len(payload)} roundtrip={roundtrip} match={matched}")
            print(f"    b64 : {payload}")
            print(f"    text: {decoded}")
    print()
    return ok


def inspect_header_tags() -> None:
    print("=== HEADER TAG HEX INSPECTION ===")
    prefix = 0x7A
    print(f"  0x7A = {prefix} (ASCII {chr(prefix)!r})")
    for suffix_hex in ("14", "15", "16", "17"):
        val = int(suffix_hex, 16)
        printable = chr(val) if 32 <= val <= 126 else "non-printable control"
        print(f"  7A-{suffix_hex}: 0x{suffix_hex} = {val} ({printable})")


def main() -> int:
    audit_7a14_ocr()
    ok = verify_transmissions()
    inspect_header_tags()
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
