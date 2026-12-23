from pathlib import Path
import struct
import hashlib


def u16(data, offset):
    return struct.unpack_from("<H", data, offset)[0]


def u32(data, offset):
    return struct.unpack_from("<I", data, offset)[0]


def unpack_garc(data):
    assert data[:4] == b"CRAG", "Invalid GARC magic"
    assert u16(data, 10) == 0x0400, "Unsupported GARC version"
    assert u32(data, 20) == len(data), "Invalid archive size"

    fato = u32(data, 4)
    data_offset = u32(data, 16)

    assert data[fato:fato+4] == b"OTAF"

    count = u16(data, fato + 8)
    fatb = fato + u32(data, fato + 4)

    assert data[fatb:fatb+4] == b"BTAF"

    files = {}

    for index in range(count):
        offset = u32(data, fato + 12 + index * 4)
        pos = fatb + 12 + offset

        vector = u32(data, pos)
        pos += 4

        for subindex in range(32):
            if not vector & (1 << subindex):
                continue

            start, end, length = struct.unpack_from(
                "<III", data, pos
            )
            pos += 12

            assert start + length <= end
            assert data_offset + end <= len(data)

            files[index, subindex] = data[
                data_offset + start:
                data_offset + start + length
            ]

    return files


def crypt_line(data, index):
    assert len(data) % 2 == 0

    key = (0x7C89 + index * 0x2983) & 0xFFFF
    result = bytearray()

    for pos in range(0, len(data), 2):
        value = u16(data, pos) ^ key
        result.extend(struct.pack("<H", value))
        key = ((key << 3) | (key >> 13)) & 0xFFFF

    return bytes(result)


def decode_textfile(data):
    assert len(data) >= 20
    assert u16(data, 0) == 1
    assert u32(data, 8) == 0

    count = u16(data, 2)
    total = u32(data, 4)
    section = u32(data, 12)

    assert section + total == len(data)
    assert u32(data, section) == total

    lines = []

    for index in range(count):
        entry = section + 4 + index * 8
        offset = section + u32(data, entry)
        length = u16(data, entry + 4) * 2

        assert offset + length <= len(data)

        encrypted = data[offset:offset + length]
        decrypted = crypt_line(encrypted, index)

        assert crypt_line(decrypted, index) == encrypted

        lines.append(decrypted)

    return lines


def display_line(data):
    return data.decode(
        "utf-16-le", errors="backslashreplace"
    ).rstrip("\x00")


def inspect_archive(path):
    data = path.read_bytes()
    files = unpack_garc(data)

    decoded = 0
    failed = 0
    line_count = 0
    samples = []

    for (index, subindex), payload in files.items():
        try:
            lines = decode_textfile(payload)
        except (AssertionError, struct.error):
            failed += 1
            continue

        decoded += 1
        line_count += len(lines)

        for line in lines:
            sample = display_line(line)

            if len(sample) >= 15 and len(samples) < 8:
                samples.append(sample[:150])

    print(f"Archive: {path}")
    print(f"SHA256: {hashlib.sha256(data).hexdigest()}")
    print(f"Entries: {len(files)}")
    print(f"Decoded TextFiles: {decoded}")
    print(f"Failed TextFiles: {failed}")
    print(f"Text lines: {line_count}")

    for sample in samples:
        print(f"  {sample!r}")

    print()


if __name__ == "__main__":
    for game in ("x", "x-update"):
        root = Path("extracted") / game / "romfs"

        print(f"\n=== {game.upper()} ===\n")

        for number in range(72, 88):
            relative = f"a/0/{number // 10}/{number % 10}"
            path = root / relative

            if path.is_file():
                inspect_archive(path)
