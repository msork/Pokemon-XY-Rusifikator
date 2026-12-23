import json
import os
import unicodedata

TOKEN = "__XY_CTRL_000__"

ITEM_GRAMMAR_MODEL = "deterministic-item-grammar-v1"

SIGNATURE = [
    0x0010,
    0x0003,
    0x1101,
    0x00FE
]

def decode_forms(text, raw):

    if len(raw) != 5 or raw[:4] != SIGNATURE:
        raise ValueError("unexpected_control_signature")

    if text.count(TOKEN) != 1:
        raise ValueError("unexpected_placeholder_layout")

    prefix, tail = text.split(TOKEN, 1)

    first = raw[4] & 0xFF
    second = raw[4] >> 8

    end = first + second

    if end > len(tail):
        raise ValueError("invalid_branch_lengths")

    remainder = tail[end:]

    return (
        prefix + tail[:first] + remainder,
        prefix + tail[first:end] + remainder
    )

def validate_name(name):

    if not name or not name.strip():
        raise ValueError("empty_reference_name")

    if "__XY_CTRL_" in name:
        raise ValueError("reference_contains_controls")

    if any(
        unicodedata.category(char) in ("Cc", "Cs", "Co")
        or ord(char) > 0xFFFF
        for char in name
    ):
        raise ValueError("invalid_reference_characters")

def build_item_override(db, row):

    if row["archive"] != "game" or row["file"] != 95:
        raise ValueError("wrong_archive")

    controls = json.loads(row["controls_json"])

    if len(controls) != 1:
        raise ValueError("unexpected_control_count")

    raw = controls[0]

    references = []

    for file in (96, 97):

        reference = db.execute("""
            SELECT *
            FROM entries
            WHERE archive = 'game'
              AND file = ?
              AND subfile = 0
              AND line = ?
        """, (file, row["line"])).fetchone()

        if reference is None:
            raise ValueError("missing_reference")

        if reference["status"] not in ("approved", "draft"):
            raise ValueError("reference_not_translated")

        references.append(reference)

    singular, plural = references

    original_forms = decode_forms(
        row["source"], raw
    )

    if original_forms != (
        singular["source"],
        plural["source"]
    ):
        raise ValueError("original_forms_mismatch")

    ru_singular = singular["translation"]
    ru_plural = plural["translation"]

    validate_name(ru_singular)
    validate_name(ru_plural)

    prefix = os.path.commonprefix([
        ru_singular, ru_plural
    ])

    first = ru_singular[len(prefix):]
    second = ru_plural[len(prefix):]

    if len(first) > 255 or len(second) > 255:
        raise ValueError("branch_too_long")

    replacement_raw = raw[:4] + [
        len(first) | (len(second) << 8)
    ]

    display = prefix + TOKEN + first + second

    assert decode_forms(
        display, replacement_raw
    ) == (ru_singular, ru_plural)

    segments = []

    if prefix:
        segments.append({"text": prefix})

    segments.append({
        "raw": replacement_raw
    })

    if first or second:
        segments.append({
            "text": first + second
        })

    return segments, display
