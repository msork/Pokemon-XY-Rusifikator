import json

CONDITIONAL_CODES = {0x1100, 0x1101}

def get_code(raw):
    if len(raw) >= 3 and raw[0] == 0x0010:
        return raw[2]
    return None

def conditional_controls(row):
    return [
        (index, raw)
        for index, raw in enumerate(
            json.loads(row["controls_json"])
        )
        if get_code(raw) in CONDITIONAL_CODES
    ]

def expand_source(row, branch):

    assert branch in (0, 1)

    segments = json.loads(row["segments_json"])

    output = []

    index = 0
    control_index = 0

    while index < len(segments):

        segment = segments[index]

        if "text" in segment:

            output.append(segment["text"])
            index += 1
            continue

        raw = segment["raw"]
        code = get_code(raw)

        if code not in CONDITIONAL_CODES:

            output.append(
                f"__XY_CTRL_{control_index:03d}__"
            )

        else:

            assert len(raw) == 5
            assert raw[1] == 3

            first_length = raw[4] & 0xFF
            second_length = raw[4] >> 8

            total = first_length + second_length

            if total:

                assert index + 1 < len(segments)

                following = segments[index + 1]

                assert "text" in following

                encoded = following["text"].encode(
                    "utf-16-le"
                )

                boundary = first_length * 2
                end = total * 2

                assert end <= len(encoded)

                alternatives = [
                    encoded[:boundary].decode("utf-16-le"),
                    encoded[boundary:end].decode("utf-16-le")
                ]

                remainder = encoded[end:].decode(
                    "utf-16-le"
                )

                output.append(alternatives[branch])
                output.append(remainder)

                index += 1

        control_index += 1
        index += 1

    assert control_index == len(
        json.loads(row["controls_json"])
    )

    return "".join(output)
