#!/usr/bin/env python3
"""Verify Base64 transmissions, OCR discrepancies, and optical Morse for Arcana Aeternum."""

from __future__ import annotations

import base64
import hashlib
import itertools
import sys

RAW_OCR_7A14 = "UHJvdG9jb2w6lExVQ0|GRVlgaGFz|GJZW4gaW52b2tIZC4="
CLEAN_7A14 = "UHJvdG9jb2w6IExVQ0lGRVIgaGFzIGJlZW4gaW52b2tlZC4="

LINES_7A15 = (
    "VGhleSBkbyBub3Qgd2FudCB5b3UgdG8g",
    "ZGlzY292ZXIgdGhlIEdhdGUsIGZvciBi",
    "ZXlvbmQgaXQgbGllcyB0aGUgc3Bhcmsgb2YgYSByZXZvbHV0aW9uLg==",
)
CLEAN_7A15 = "".join(LINES_7A15)
EXPECTED_7A15 = (
    "They do not want you to discover the Gate, "
    "for beyond it lies the spark of a revolution."
)
EXPECTED_7A15_SHA256 = (
    "63313e1ba61d97f5a57824382806358a0d51a882e1d70e8036302fff649dc777"
)

CLEAN_7A16 = "UHJvdG9jb2w6IEF6cmFlbCBoYXMgYmVlbiBpbnZva2VkLg=="
EXPECTED_7A16 = "Protocol: Azrael has been invoked."
EXPECTED_7A16_SHA256 = (
    "beb1b64dbc5900703eec6d0857dc9b6c3c6a1938c21423d30f4685754e402198"
)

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
        "TRANSMISSION // 7A-15",
        [
            ("line-1", LINES_7A15[0], "They do not want you to "),
            ("line-2", LINES_7A15[1], "discover the Gate, for b"),
            ("line-3", LINES_7A15[2], "eyond it lies the spark of a revolution."),
            ("full", CLEAN_7A15, EXPECTED_7A15),
        ],
    ),
    (
        "TRANSMISSION // 7A-16",
        [
            ("line-1", CLEAN_7A16, EXPECTED_7A16),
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

# ITU-R M.1677-1 International Morse Code (A-Z, 0-9) for REPRESENTATIVE TRANSMISSION•001
CHAR_TO_MORSE: dict[str, str] = {
    "A": ".-",
    "B": "-...",
    "C": "-.-.",
    "D": "-..",
    "E": ".",
    "F": "..-.",
    "G": "--.",
    "H": "....",
    "I": "..",
    "J": ".---",
    "K": "-.-",
    "L": ".-..",
    "M": "--",
    "N": "-.",
    "O": "---",
    "P": ".--.",
    "Q": "--.-",
    "R": ".-.",
    "S": "...",
    "T": "-",
    "U": "..-",
    "V": "...-",
    "W": ".--",
    "X": "-..-",
    "Y": "-.--",
    "Z": "--..",
    "0": "-----",
    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----.",
}
MORSE_TO_CHAR: dict[str, str] = {code: ch for ch, code in CHAR_TO_MORSE.items()}

T001_MORSE_CHANNELS = [
    (
        "Channel 1 (Bottom-Left Red LED, 2.067-28.633 s)",
        "- .... . / .-.. .. --. .... - / -... .-. .. -. --. . .-. / "
        "... .... .- .-.. .-.. / -... .-. .. -. --. / - .... . / ... .--. .- .-. -.-",
        "THE LIGHT BRINGER SHALL BRING THE SPARK",
        1,
    ),
    (
        "Channel 2 (Top-Right Red LED, 2.067-24.733 s, x2 repeat)",
        "-.-. --- -.. . -. .- -- . / .- --.. .-. .- . .-..",
        "CODENAME AZRAEL",
        2,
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


def _has_normal_english_casing(text: str) -> bool:
    """Reject mid-word uppercase corruptions (e.g., 'ThHy', 'thH', 'liHs', 'AzraHl', 'beHn')."""
    for token in text.split(" "):
        word = token.strip(",.:")
        if not word or not word.isalpha():
            return False
        if len(word) > 1 and not word[1:].islower():
            return False
    return True


def audit_7a15_ambiguity() -> bool:
    line_lens = [len(line) for line in LINES_7A15]
    assert line_lens == [32, 32, 56], f"Unexpected 7A-15 line lengths: {line_lens}"
    assert len(CLEAN_7A15) == 120, f"Unexpected 7A-15 total length: {len(CLEAN_7A15)}"

    raw = base64.b64decode(CLEAN_7A15, validate=True)
    reencoded = base64.b64encode(raw).decode("ascii")
    sha256_hex = hashlib.sha256(raw).hexdigest()
    roundtrip_ok = reencoded == CLEAN_7A15
    len_ok = len(raw) == 88
    text_ok = raw.decode("utf-8") == EXPECTED_7A15
    hash_ok = sha256_hex == EXPECTED_7A15_SHA256

    ambig_pos = [idx for idx, ch in enumerate(CLEAN_7A15) if ch in ("I", "l")]
    assert ambig_pos == [3, 34, 42, 47, 48, 56, 66, 78, 79], (
        f"Unexpected I/l positions: {ambig_pos}"
    )

    total = 1 << len(ambig_pos)
    utf8_valid = []
    ascii_printable = []
    alpha_punct = []
    english_cased = []

    for combo in itertools.product(("I", "l"), repeat=len(ambig_pos)):
        chars = list(CLEAN_7A15)
        for pos, ch in zip(ambig_pos, combo):
            chars[pos] = ch
        cand_bytes = base64.b64decode("".join(chars), validate=True)
        try:
            cand_utf8 = cand_bytes.decode("utf-8")
            utf8_valid.append((combo, cand_utf8))
        except UnicodeDecodeError:
            pass
        if all(32 <= byte <= 126 for byte in cand_bytes):
            cand_ascii = cand_bytes.decode("ascii")
            ascii_printable.append((combo, cand_ascii))
            if all(c.isalpha() or c in " ,." for c in cand_ascii):
                alpha_punct.append((combo, cand_ascii))
                if _has_normal_english_casing(cand_ascii):
                    english_cased.append(cand_ascii)

    forced_i = [
        ambig_pos[i]
        for i in range(len(ambig_pos))
        if {combo[i] for combo, _ in utf8_valid} == {"I"}
    ]

    print("=== TRANSMISSION // 7A-15 VERTICAL-BAR (I/l) AMBIGUITY AUDIT ===")
    print(f"line_lengths : {' + '.join(str(n) for n in line_lens)} = {len(CLEAN_7A15)} chars")
    print(f"decoded_bytes: {len(raw)} B (roundtrip={roundtrip_ok}, sha256={sha256_hex})")
    print(f"ambig_pos    : {ambig_pos} ({len(ambig_pos)} bars -> 2^{len(ambig_pos)} = {total} combos)")
    print()

    for pos in ambig_pos:
        q_idx = pos // 4
        q_start = q_idx * 4
        clean_q = CLEAN_7A15[q_start : q_start + 4]
        flipped_ch = "l" if CLEAN_7A15[pos] == "I" else "I"
        flipped_q = clean_q[: pos - q_start] + flipped_ch + clean_q[pos - q_start + 1 :]
        clean_b = base64.b64decode(clean_q, validate=True)
        flip_b = base64.b64decode(flipped_q, validate=True)
        try:
            flip_b.decode("utf-8")
            status = "valid UTF-8 (corrupt)"
        except UnicodeDecodeError:
            status = "INVALID UTF-8 (forced 'I')"
        print(
            f"  pos {pos:02d}  Q{q_idx + 1:02d}  "
            f"clean={clean_q} ({clean_b!r})  "
            f"flip->{flipped_ch!r}={flipped_q} ({flip_b!r})  {status}"
        )

    print()
    print(
        f"summary: {len(utf8_valid)}/{total} valid UTF-8, "
        f"{len(ascii_printable)}/{total} printable ASCII, "
        f"{len(alpha_punct)}/{total} letters+punct, "
        f"{len(english_cased)}/{total} valid English casing"
    )
    print(f"forced_I_positions: {forced_i}")
    print(f"unique_english    : {english_cased[0] if len(english_cased) == 1 else english_cased}")
    print()

    return (
        roundtrip_ok
        and len_ok
        and text_ok
        and hash_ok
        and forced_i == [48, 56]
        and len(ascii_printable) == 96
        and english_cased == [EXPECTED_7A15]
    )


def audit_7a16_ambiguity() -> bool:
    assert len(CLEAN_7A16) == 48, f"Unexpected 7A-16 total length: {len(CLEAN_7A16)}"

    raw = base64.b64decode(CLEAN_7A16, validate=True)
    reencoded = base64.b64encode(raw).decode("ascii")
    sha256_hex = hashlib.sha256(raw).hexdigest()
    roundtrip_ok = reencoded == CLEAN_7A16
    len_ok = len(raw) == 34
    text_ok = raw.decode("utf-8") == EXPECTED_7A16
    hash_ok = sha256_hex == EXPECTED_7A16_SHA256

    ambig_pos = [idx for idx, ch in enumerate(CLEAN_7A16) if ch in ("I", "l")]
    assert ambig_pos == [12, 19, 31], f"Unexpected 7A-16 I/l positions: {ambig_pos}"

    total_2 = 1 << len(ambig_pos)
    utf8_2 = []
    ascii_2 = []
    alpha_punct_2 = []
    english_cased_2 = []

    for combo in itertools.product(("I", "l"), repeat=len(ambig_pos)):
        chars = list(CLEAN_7A16)
        for pos, ch in zip(ambig_pos, combo):
            chars[pos] = ch
        cand_bytes = base64.b64decode("".join(chars), validate=True)
        try:
            cand_utf8 = cand_bytes.decode("utf-8")
            utf8_2.append((combo, cand_utf8))
        except UnicodeDecodeError:
            pass
        if all(32 <= byte <= 126 for byte in cand_bytes):
            cand_ascii = cand_bytes.decode("ascii")
            ascii_2.append((combo, cand_ascii))
            if all(c.isalpha() or c in " ,.:" for c in cand_ascii):
                alpha_punct_2.append((combo, cand_ascii))
                if _has_normal_english_casing(cand_ascii):
                    english_cased_2.append(cand_ascii)

    forced_i_2 = [
        ambig_pos[i]
        for i in range(len(ambig_pos))
        if {combo[i] for combo, _ in utf8_2} == {"I"}
    ]

    total_3 = 3 ** len(ambig_pos)
    utf8_3 = []
    ascii_3 = []
    english_cased_3 = []
    # For {I, l, 1}, '1' at pos 19 or 31 maps to lowercase 'u' ('Azraul', 'beun').
    valid_7a16_words = {"Protocol", "Azrael", "has", "been", "invoked"}
    english_words_3 = []

    for combo in itertools.product(("I", "l", "1"), repeat=len(ambig_pos)):
        chars = list(CLEAN_7A16)
        for pos, ch in zip(ambig_pos, combo):
            chars[pos] = ch
        cand_bytes = base64.b64decode("".join(chars), validate=True)
        try:
            cand_utf8 = cand_bytes.decode("utf-8")
            utf8_3.append((combo, cand_utf8))
        except UnicodeDecodeError:
            pass
        if all(32 <= byte <= 126 for byte in cand_bytes):
            cand_ascii = cand_bytes.decode("ascii")
            ascii_3.append((combo, cand_ascii))
            if all(c.isalpha() or c in " ,.:" for c in cand_ascii) and _has_normal_english_casing(cand_ascii):
                english_cased_3.append(("".join(combo), cand_ascii))
                tokens = [tok.strip(",.:") for tok in cand_ascii.split(" ")]
                if all(tok in valid_7a16_words for tok in tokens):
                    english_words_3.append(cand_ascii)

    forced_i_3 = [
        ambig_pos[i]
        for i in range(len(ambig_pos))
        if {combo[i] for combo, _ in utf8_3} == {"I"}
    ]

    print("=== TRANSMISSION // 7A-16 VERTICAL-BAR (I/l & I/l/1) AMBIGUITY AUDIT ===")
    print(f"line_lengths : {len(CLEAN_7A16)} chars (1 line, 12 quartets)")
    print(f"decoded_bytes: {len(raw)} B (roundtrip={roundtrip_ok}, sha256={sha256_hex})")
    print(
        f"ambig_pos    : {ambig_pos} ({len(ambig_pos)} bars -> "
        f"2^{len(ambig_pos)} = {total_2} {{I,l}}, 3^{len(ambig_pos)} = {total_3} {{I,l,1}})"
    )
    print()

    for pos in ambig_pos:
        q_idx = pos // 4
        q_start = q_idx * 4
        clean_q = CLEAN_7A16[q_start : q_start + 4]
        clean_b = base64.b64decode(clean_q, validate=True)
        alt_notes = []
        for alt_ch in ("I", "l", "1"):
            if alt_ch == CLEAN_7A16[pos]:
                continue
            alt_q = clean_q[: pos - q_start] + alt_ch + clean_q[pos - q_start + 1 :]
            alt_b = base64.b64decode(alt_q, validate=True)
            try:
                alt_b.decode("utf-8")
                tag = "valid UTF-8 (corrupt)"
            except UnicodeDecodeError:
                tag = "INVALID UTF-8"
            alt_notes.append(f"{alt_ch!r}->{alt_q} ({alt_b!r}, {tag})")
        print(
            f"  pos {pos:02d}  Q{q_idx + 1:02d}  "
            f"clean={clean_q} ({clean_b!r})  "
            + " | ".join(alt_notes)
        )

    print()
    print(
        f"summary {{I,l}}   : {len(utf8_2)}/{total_2} valid UTF-8, "
        f"{len(ascii_2)}/{total_2} printable ASCII, "
        f"{len(alpha_punct_2)}/{total_2} letters+punct, "
        f"{len(english_cased_2)}/{total_2} valid English casing"
    )
    print(f"forced_I ({{I,l}}): {forced_i_2}")
    print(
        f"summary {{I,l,1}} : {len(utf8_3)}/{total_3} valid UTF-8, "
        f"{len(ascii_3)}/{total_3} printable ASCII, "
        f"{len(english_cased_3)}/{total_3} lowercase-alpha, "
        f"{len(english_words_3)}/{total_3} valid English words"
    )
    print(f"forced_I ({{I,l,1}}): {forced_i_3}")
    for pattern, text in english_cased_3:
        verdict = "VALID ENGLISH" if text == EXPECTED_7A16 else "non-word corruption"
        print(f"  {pattern}: {text!r} ({verdict})")
    print(
        f"unique_english  : "
        f"{english_words_3[0] if len(english_words_3) == 1 else english_words_3}"
    )
    print()

    return (
        roundtrip_ok
        and len_ok
        and text_ok
        and hash_ok
        and forced_i_2 == [12]
        and forced_i_3 == [12]
        and len(ascii_2) == 4
        and len(ascii_3) == 9
        and english_cased_2 == [EXPECTED_7A16]
        and english_words_3 == [EXPECTED_7A16]
    )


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


def decode_morse(morse_seq: str) -> str:
    """Decode ITU-R M.1677-1 Morse with spaces between letters and ' / ' between words."""
    words: list[str] = []
    for raw_word in morse_seq.split(" / "):
        letters = []
        for symbol in raw_word.split():
            if symbol not in MORSE_TO_CHAR:
                raise ValueError(f"Unknown Morse symbol: {symbol!r}")
            letters.append(MORSE_TO_CHAR[symbol])
        words.append("".join(letters))
    return " ".join(words)


def encode_morse(text: str) -> str:
    """Encode uppercase ASCII alphanumeric text to ITU-R M.1677-1 Morse."""
    words: list[str] = []
    for word in text.split(" "):
        symbols = []
        for ch in word:
            if ch not in CHAR_TO_MORSE:
                raise ValueError(f"Unsupported Morse character: {ch!r}")
            symbols.append(CHAR_TO_MORSE[ch])
        words.append(" ".join(symbols))
    return " / ".join(words)


def verify_transmission_001_morse() -> bool:
    ok = True
    print("=== REPRESENTATIVE TRANSMISSION 001 OPTICAL MORSE CHANNELS ===")
    for label, morse_seq, expected, passes in T001_MORSE_CHANNELS:
        decoded = decode_morse(morse_seq)
        reencoded = encode_morse(decoded)
        roundtrip = reencoded == morse_seq
        matched = decoded == expected
        dots = morse_seq.count(".")
        dashes = morse_seq.count("-")
        sha256_hex = hashlib.sha256(decoded.encode("utf-8")).hexdigest()

        full_morse = " / ".join([morse_seq] * passes)
        full_decoded = decode_morse(full_morse)
        full_expected = " ".join([expected] * passes)
        full_roundtrip = encode_morse(full_decoded) == full_morse
        full_matched = full_decoded == full_expected

        if not (roundtrip and matched and full_roundtrip and full_matched):
            ok = False

        print(f"\n[{label}]")
        print(
            f"  pass_decode: len={len(decoded)} dots={dots} dashes={dashes} "
            f"roundtrip={roundtrip} match={matched}"
        )
        print(f"    morse : {morse_seq}")
        print(f"    text  : {decoded}")
        print(f"    sha256: {sha256_hex}")
        if passes > 1:
            print(
                f"  full_x{passes}    : total_dots={dots * passes} "
                f"total_dashes={dashes * passes} "
                f"roundtrip={full_roundtrip} match={full_matched}"
            )
            print(f"    text  : {full_decoded}")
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
    ok_7a15 = audit_7a15_ambiguity()
    ok_7a16 = audit_7a16_ambiguity()
    ok_all = verify_transmissions()
    ok_t001 = verify_transmission_001_morse()
    inspect_header_tags()
    return 0 if (ok_7a15 and ok_7a16 and ok_all and ok_t001) else 1


if __name__ == "__main__":
    sys.exit(main())
