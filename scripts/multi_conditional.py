import json
import re
import unicodedata

from itertools import product

from conditional_source import (
    get_code,
    conditional_controls,
    CONDITIONAL_CODES
)

TOKEN = re.compile(r"__XY_CTRL_\d+__")


def selector_keys(row):

    return list(dict.fromkeys(
        (raw[2], raw[3])
        for _, raw in conditional_controls(row)
    ))


def combinations(row):

    return list(product(
        (0, 1),
        repeat=len(selector_keys(row))
    ))


def expand_assignment(row, bits):

    keys = selector_keys(row)

    assert len(bits) == len(keys)
    assert all(bit in (0, 1) for bit in bits)

    assignment = dict(zip(keys, bits))

    segments = json.loads(row["segments_json"])
    controls = json.loads(row["controls_json"])

    result = []
    position = 0
    control_index = 0

    while position < len(segments):

        segment = segments[position]

        if "text" in segment:

            result.append(segment["text"])
            position += 1
            continue

        raw = segment["raw"]

        assert raw == controls[control_index]

        if get_code(raw) not in CONDITIONAL_CODES:

            result.append(
                f"__XY_CTRL_{control_index:03d}__"
            )

        else:

            assert len(raw) == 5
            assert raw[1] == 3

            branch = assignment[(raw[2], raw[3])]

            first_length = raw[4] & 255
            second_length = raw[4] >> 8

            total = first_length + second_length

            if total:

                position += 1

                following = segments[position]

                assert "text" in following

                encoded = following["text"].encode(
                    "utf-16-le"
                )

                boundary = first_length * 2
                end = total * 2

                assert end <= len(encoded)

                alternatives = (
                    encoded[:boundary],
                    encoded[boundary:end]
                )

                result.append(
                    alternatives[branch].decode(
                        "utf-16-le"
                    )
                )

                result.append(
                    encoded[end:].decode(
                        "utf-16-le"
                    )
                )

        control_index += 1
        position += 1

    assert control_index == len(controls)

    return "".join(result)


def encode_matrix(row, texts):

    from conditional_grammar import (
        encode_branch_interval
    )

    controls = json.loads(row["controls_json"])

    keys = selector_keys(row)
    states = combinations(row)

    assert len(texts) == len(states)

    grammar = conditional_controls(row)
    grammar_indexes = {i for i, _ in grammar}

    retained = [
        i for i in range(len(controls))
        if i not in grammar_indexes
    ]

    expected = [
        f"__XY_CTRL_{i:03d}__"
        for i in retained
    ]

    intervals = [[]]

    for i, raw in enumerate(controls):

        if i in grammar_indexes:
            intervals[-1].append(raw)
        else:
            intervals.append([])

    variants = []

    for text in texts:

        assert TOKEN.findall(text) == expected

        assert not any(
            ord(c) > 0xFFFF
            or unicodedata.category(c) in {
                "Cc", "Cs", "Co"
            }
            for c in text
        )

        parts = TOKEN.split(text)

        assert len(parts) == len(intervals)

        assert all(
            "__XY_CTRL_" not in part
            for part in parts
        )

        variants.append(parts)

    segments = []

    for position, originals in enumerate(intervals):

        table = {
            state: parts[position]
            for state, parts in zip(states, variants)
        }

        dependencies = []

        for j in range(len(keys)):

            for state in states:

                flipped = (
                    state[:j]
                    + (1 - state[j],)
                    + state[j + 1:]
                )

                if table[state] != table[flipped]:
                    dependencies.append(j)
                    break

        if not dependencies:

            common = table[states[0]]

            if common:
                segments.append({"text": common})

            for raw in originals:
                segments.append({
                    "raw": raw[:4] + [0]
                })

        else:

            assert len(dependencies) == 1, (
                "Multiple independent dependencies "
                f"in interval {position}"
            )

            dependency = dependencies[0]

            key = keys[dependency]

            assert any(
                (raw[2], raw[3]) == key
                for raw in originals
            ), "Conditional text moved outside its interval"

            alternatives = {}

            for state, text in table.items():

                bit = state[dependency]

                if bit in alternatives:
                    assert alternatives[bit] == text

                alternatives[bit] = text

            inserted = False

            for raw in originals:

                if (
                    not inserted
                    and (raw[2], raw[3]) == key
                ):

                    segments.extend(
                        encode_branch_interval(
                            raw,
                            alternatives[0],
                            alternatives[1]
                        )
                    )

                    inserted = True

                else:

                    segments.append({
                        "raw": raw[:4] + [0]
                    })

            assert inserted

        if position < len(retained):

            segments.append({
                "raw": controls[retained[position]]
            })

    encoded_controls = [
        segment["raw"]
        for segment in segments
        if "raw" in segment
    ]

    assert len(encoded_controls) == len(controls)

    for i, (original, encoded) in enumerate(
        zip(controls, encoded_controls)
    ):

        if i in grammar_indexes:
            assert original[:4] == encoded[:4]
        else:
            assert original == encoded

    reconstructed = {
        "segments_json": json.dumps(
            segments, ensure_ascii=False
        ),
        "controls_json": json.dumps(encoded_controls)
    }

    for state, expected_text in zip(states, texts):

        actual = expand_assignment(
            reconstructed, state
        )

        assert actual == expected_text, (
            f"Round-trip mismatch: {state}"
        )

    return segments
