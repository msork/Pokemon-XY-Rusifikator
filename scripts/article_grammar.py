import json
import re
import unicodedata

ARTICLE_CODES = {0x1302, 0x1303}
CONDITIONAL = set(range(0x1100, 0x1108))

ARTICLE_SUFFIX = "+article-omission-v1"

CONTROL = re.compile(r"__XY_CTRL_\d+__")

def token(index):
    return f"__XY_CTRL_{index:03d}__"

def code(raw):

    if len(raw) >= 3 and raw[0] == 0x0010:
        return raw[2]

    return None

def article_indexes(row):

    controls = json.loads(row["controls_json"])

    indexes = []

    for index, raw in enumerate(controls):

        if code(raw) not in ARTICLE_CODES:
            continue

        assert len(raw) == 4
        assert raw[1] == 2

        indexes.append(index)

    return indexes

def has_conditional(row):

    return any(
        code(raw) in CONDITIONAL
        for raw in json.loads(row["controls_json"])
    )

def is_article_override(row):

    return (row["model"] or "").endswith(
        ARTICLE_SUFFIX
    )

def remove_articles(row, text):

    controls = json.loads(row["controls_json"])
    indexes = article_indexes(row)

    assert indexes
    assert not has_conditional(row)

    assert CONTROL.findall(text) == [
        token(i) for i in range(len(controls))
    ]

    for index in indexes:

        assert text.count(token(index)) == 1

        text = text.replace(token(index), "", 1)

    expected = [
        token(i)
        for i in range(len(controls))
        if i not in indexes
    ]

    assert CONTROL.findall(text) == expected

    return text

def restore_article_segments(row):

    assert is_article_override(row)

    controls = json.loads(row["controls_json"])
    removed = article_indexes(row)

    assert removed
    assert not has_conditional(row)

    text = row["translation"]

    assert text is not None

    expected = [
        token(i)
        for i in range(len(controls))
        if i not in removed
    ]

    assert CONTROL.findall(text) == expected

    segments = []

    for part in re.split(
        r"(__XY_CTRL_\d+__)", text
    ):

        if not part:
            continue

        if CONTROL.fullmatch(part):

            index = int(
                part.removeprefix(
                    "__XY_CTRL_"
                ).removesuffix("__")
            )

            assert index not in removed

            segments.append({
                "raw": controls[index]
            })

        else:

            assert "__XY_CTRL_" not in part

            assert not any(
                unicodedata.category(c) in (
                    "Cc", "Cs", "Co"
                )
                or ord(c) > 0xFFFF
                for c in part
            )

            segments.append({
                "text": part
            })

    assert [
        segment["raw"]
        for segment in segments
        if "raw" in segment
    ] == [
        raw
        for index, raw in enumerate(controls)
        if index not in removed
    ]

    return segments
