import json
import unicodedata

from conditional_source import (
    conditional_controls,
    expand_source
)

CONDITIONAL_SUFFIX = "+conditional-grammar-v1"

def encode_variants(row, first, second):

    controls = json.loads(row["controls_json"])

    assert len(controls) == 1

    grammar = conditional_controls(row)

    assert len(grammar) == 1

    _, original = grammar[0]

    assert len(original) == 5
    assert original[1] == 3

    for text in (first, second):

        assert text.strip()
        assert "__XY_CTRL_" not in text

        assert not any(
            unicodedata.category(char) in (
                "Cc", "Cs", "Co"
            )
            or ord(char) > 0xFFFF
            for char in text
        )


    # Find the shared prefix.

    prefix_length = 0

    while (
        first != second
        and prefix_length < min(len(first), len(second))
        and first[prefix_length] == second[prefix_length]
    ):
        prefix_length += 1

    prefix = first[:prefix_length]

    a = first[prefix_length:]
    b = second[prefix_length:]

    # Find the shared suffix without overlapping the prefix.

    suffix_length = 0

    while (
        a != b
        and suffix_length < min(len(a), len(b))
        and a[-suffix_length - 1] == b[-suffix_length - 1]
    ):
        suffix_length += 1

    suffix = ""

    if suffix_length:

        suffix = a[-suffix_length:]

        a = a[:-suffix_length]
        b = b[:-suffix_length]

    # Recalculate the UTF-16 branch lengths.

    a_length = len(a.encode("utf-16-le")) // 2
    b_length = len(b.encode("utf-16-le")) // 2

    assert a_length <= 255
    assert b_length <= 255

    raw = original[:4] + [
        a_length | (b_length << 8)
    ]

    segments = []

    if prefix:
        segments.append({"text": prefix})

    segments.append({"raw": raw})

    if a or b or suffix:
        segments.append({"text": a + b + suffix})

    # Independently reconstruct both alternatives.

    test = {
        "segments_json": json.dumps(
            segments, ensure_ascii=False
        ),
        "controls_json": json.dumps([raw])
    }

    assert expand_source(test, 0) == first
    assert expand_source(test, 1) == second

    # Preserve opcode, argument count and selector.

    assert raw[:4] == original[:4]

    return segments


def is_conditional_override(row):

    return (
        row["model"] or ""
    ).endswith(CONDITIONAL_SUFFIX)


def render_encoded_segments(segments):

    result = []
    index = 0

    for segment in segments:

        if "text" in segment:

            result.append(segment["text"])

        elif "raw" in segment:

            result.append(
                f"__XY_CTRL_{index:03d}__"
            )

            index += 1

    return "".join(result)


def restore_conditional_segments(db, row):

    import hashlib

    assert is_conditional_override(row)

    override = db.execute("""
        SELECT source_sha256, first_text, second_text
        FROM conditional_overrides
        WHERE entry_id = ?
    """, (row["id"],)).fetchone()

    assert override is not None

    expected_hash, first, second = override

    assert hashlib.sha256(
        row["segments_json"].encode("utf-8")
    ).hexdigest() == expected_hash

    segments = encode_variants(
        row, first, second
    )

    assert render_encoded_segments(segments) == row["translation"]

    return segments


import re

_text_only_encoder = encode_variants

RUNTIME_TOKEN = re.compile(r"__XY_CTRL_\d+__")


def encode_branch_interval(original, first, second):

    prefix_length = 0

    while (
        prefix_length < min(len(first), len(second))
        and first[prefix_length] == second[prefix_length]
    ):
        prefix_length += 1

    prefix = first[:prefix_length]

    a = first[prefix_length:]
    b = second[prefix_length:]

    suffix_length = 0

    while (
        suffix_length < min(len(a), len(b))
        and a[-suffix_length - 1] == b[-suffix_length - 1]
    ):
        suffix_length += 1

    suffix = ""

    if suffix_length:

        suffix = a[-suffix_length:]
        a = a[:-suffix_length]
        b = b[:-suffix_length]

    a_length = len(a.encode("utf-16-le")) // 2
    b_length = len(b.encode("utf-16-le")) // 2

    assert a_length <= 255
    assert b_length <= 255

    raw = original[:4] + [
        a_length | (b_length << 8)
    ]

    result = []

    if prefix:
        result.append({"text": prefix})

    result.append({"raw": raw})

    if a or b or suffix:
        result.append({"text": a + b + suffix})

    return result


def encode_variants(row, first, second):

    controls = json.loads(row["controls_json"])

    if len(controls) == 1:
        return _text_only_encoder(row, first, second)

    grammar = conditional_controls(row)

    assert len(grammar) == 1

    conditional_index, original = grammar[0]

    assert len(original) == 5
    assert original[1] == 3

    retained = [
        index for index in range(len(controls))
        if index != conditional_index
    ]

    expected = [
        f"__XY_CTRL_{index:03d}__"
        for index in retained
    ]

    variants = []

    for text in (first, second):

        assert RUNTIME_TOKEN.findall(text) == expected

        assert not any(
            unicodedata.category(char) in (
                "Cc", "Cs", "Co"
            )
            or ord(char) > 0xFFFF
            for char in text
        )

        parts = RUNTIME_TOKEN.split(text)

        assert len(parts) == len(retained) + 1

        assert all(
            "__XY_CTRL_" not in part
            for part in parts
        )

        variants.append(parts)

    segments = []

    for position, (a, b) in enumerate(zip(*variants)):

        if position == conditional_index:

            segments.extend(
                encode_branch_interval(original, a, b)
            )

        else:

            assert a == b, (
                "Unshared text outside original "
                "conditional interval"
            )

            if a:
                segments.append({"text": a})

        if position < len(retained):

            segments.append({
                "raw": controls[retained[position]]
            })

    verified_controls = [
        segment["raw"]
        for segment in segments
        if "raw" in segment
    ]

    assert len(verified_controls) == len(controls)

    for index, raw in enumerate(verified_controls):

        if index == conditional_index:

            assert raw[:4] == controls[index][:4]

        else:

            assert raw == controls[index]

    test = {
        "segments_json": json.dumps(
            segments, ensure_ascii=False
        ),
        "controls_json": json.dumps(verified_controls)
    }

    assert expand_source(test, 0) == first
    assert expand_source(test, 1) == second

    return segments


# MULTI-CONDITIONAL OVERRIDES

_single_conditional_restore = restore_conditional_segments


def restore_conditional_segments(db, row):

    if len(conditional_controls(row)) == 1:
        return _single_conditional_restore(db, row)

    import hashlib

    from multi_conditional import (
        selector_keys,
        combinations,
        encode_matrix
    )

    assert is_conditional_override(row)

    override = db.execute("""
        SELECT source_sha256,
               selectors_json,
               states_json,
               variants_json
        FROM multi_conditional_overrides
        WHERE entry_id = ?
    """, (row["id"],)).fetchone()

    assert override is not None

    expected_hash, selectors, states, variants = override

    assert hashlib.sha256(
        row["segments_json"].encode("utf-8")
    ).hexdigest() == expected_hash

    assert json.loads(selectors) == [
        list(key) for key in selector_keys(row)
    ]

    assert json.loads(states) == [
        list(state) for state in combinations(row)
    ]

    segments = encode_matrix(
        row, json.loads(variants)
    )

    assert render_encoded_segments(
        segments
    ) == row["translation"]

    return segments

