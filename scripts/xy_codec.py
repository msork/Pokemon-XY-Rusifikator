import struct

from inspect_text import u16, u32, crypt_line, unpack_garc


def words(data):
    assert len(data) % 2 == 0
    return list(struct.unpack(f"<{len(data)//2}H", data))


def word_bytes(values):
    return struct.pack(f"<{len(values)}H", *values)


def decode_line(data):
    values = words(data)
    segments = []
    buffer = []
    i = 0

    def flush():
        if buffer:
            segments.append({
                "text": word_bytes(buffer).decode(
                    "utf-16-le", errors="surrogatepass"
                )
            })
            buffer.clear()

    while i < len(values):
        value = values[i]

        if value == 0:
            flush()
            return segments, True, values[i+1:]

        if value == 0x0010:
            flush()

            assert i + 2 < len(values), "Truncated variable"

            count = values[i+1]
            code = values[i+2]

            assert count >= 1, "Invalid variable length"

            if code in (0xBE02, 0xBDFF):
                # Special control codes have one explicit argument.
                # Preserve the original declared count unchanged.
                size = 4
            else:
                size = 2 + count

            assert i + size <= len(values)

            segments.append({
                "raw": values[i:i+size]
            })

            i += size
            continue

        if (
            value < 0x20
            or 0xE000 <= value <= 0xF8FF
        ):
            flush()
            segments.append({"raw": [value]})
        else:
            buffer.append(value)

        i += 1

    flush()

    # Preserve unterminated strings without inserting a terminator.
    return segments, False, []


def encode_segments(segments):
    result = bytearray()

    for segment in segments:
        if "text" in segment:
            result.extend(
                segment["text"].encode(
                    "utf-16-le", errors="surrogatepass"
                )
            )
        elif "raw" in segment:
            result.extend(word_bytes(segment["raw"]))
        else:
            raise ValueError("Invalid text segment")

    return bytes(result)


def parse_textfile(data):
    assert len(data) >= 20

    sections, count, total, key, offset = struct.unpack_from(
        "<HHIII", data
    )

    assert sections == 1
    assert key == 0
    assert offset == 16
    assert offset + total == len(data)
    assert u32(data, offset) == total

    cursor = offset + 4 + count * 8
    records = []

    assert cursor <= len(data)

    for index in range(count):
        position = offset + 4 + index * 8

        start, length, reserved = struct.unpack_from(
            "<IHH", data, position
        )

        start += offset
        end = start + length * 2

        assert cursor <= start <= end <= len(data)

        encrypted = data[start:end]
        decrypted = crypt_line(encrypted, index)

        segments, terminated, suffix = decode_line(decrypted)

        records.append({
            "segments": segments,
            "terminated": terminated,
            "suffix": suffix,
            "reserved": reserved,
            "gap": data[cursor:start]
        })

        cursor = end

    return {
        "records": records,
        "tail": data[cursor:]
    }


def build_textfile(parsed, canonical=False):
    records = parsed["records"]
    table = bytearray()
    content = bytearray()

    for index, record in enumerate(records):
        plain = encode_segments(record["segments"])

        if record["terminated"]:
            plain += b"\x00\x00"

        if canonical:
            encrypted = crypt_line(plain, index)
            encrypted += b"\x00" * (-len(encrypted) % 4)
        else:
            plain += word_bytes(record["suffix"])
            encrypted = crypt_line(plain, index)
            content.extend(record["gap"])

        start = 4 + len(records) * 8 + len(content)
        length = len(encrypted) // 2

        assert length <= 0x7FFF

        table.extend(struct.pack(
            "<IHH",
            start,
            length,
            record["reserved"]
        ))

        content.extend(encrypted)

    if not canonical:
        content.extend(parsed["tail"])

    total = 4 + len(table) + len(content)

    header = struct.pack(
        "<HHIII",
        1,
        len(records),
        total,
        0,
        16
    )

    return (
        header
        + struct.pack("<I", total)
        + table
        + content
    )


def pack_garc(files):
    count = len(files)

    assert sorted(files) == [
        (i, 0) for i in range(count)
    ], "Archive contains unsupported subentries"

    fato_offsets = bytearray()
    fatb_entries = bytearray()
    content = bytearray()

    largest = 0

    for index in range(count):
        payload = files[index, 0]

        fato_offsets.extend(
            struct.pack("<I", len(fatb_entries))
        )

        start = len(content)
        content.extend(payload)
        content.extend(b"\xFF" * (-len(content) % 4))
        end = len(content)

        fatb_entries.extend(struct.pack(
            "<IIII", 1, start, end, len(payload)
        ))

        largest = max(largest, len(payload))

    fato = struct.pack(
        "<4sIHH",
        b"OTAF",
        12 + len(fato_offsets),
        count,
        0xFFFF
    ) + fato_offsets

    fatb = struct.pack(
        "<4sII",
        b"BTAF",
        12 + len(fatb_entries),
        count
    ) + fatb_entries

    fimb = struct.pack(
        "<4sII",
        b"BMIF",
        12,
        len(content)
    )

    offset = 28 + len(fato) + len(fatb) + len(fimb)

    header = struct.pack(
        "<4sIHHIIII",
        b"CRAG",
        28,
        0xFEFF,
        0x0400,
        4,
        offset,
        offset + len(content),
        largest
    )

    return header + fato + fatb + fimb + content
