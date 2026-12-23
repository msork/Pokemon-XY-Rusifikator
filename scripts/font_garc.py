import struct

from inspect_text import unpack_garc


def repack_garc(original, files, *, padding_byte=0x00):
    assert 0 <= padding_byte <= 255
    def u16(pos):
        return struct.unpack_from("<H", original, pos)[0]

    def u32(pos):
        return struct.unpack_from("<I", original, pos)[0]

    assert original[:4] == b"CRAG"
    assert u16(8) == 0xFEFF
    assert u16(10) == 0x0400

    data_start = u32(16)
    assert u32(20) == len(original)

    fato = u32(4)
    assert original[fato:fato+4] == b"OTAF"

    file_count = u16(fato+8)

    fatb = fato + u32(fato+4)
    assert original[fatb:fatb+4] == b"BTAF"

    entry_count = u32(fatb+8)

    fimb = fatb + u32(fatb+4)
    assert original[fimb:fimb+4] == b"BMIF"

    assert fimb + u32(fimb+4) == data_start
    assert data_start + u32(fimb+8) == len(original)

    records = []

    for file in range(file_count):
        relative = u32(fato+12+file*4)
        pos = fatb + 12 + relative

        mask = u32(pos)
        pos += 4

        for subfile in range(32):
            if not mask & (1 << subfile):
                continue

            start, end, length = struct.unpack_from(
                "<III", original, pos
            )

            assert 0 <= start <= end
            assert length <= end-start

            records.append((
                (file, subfile),
                pos,
                start,
                end,
                length
            ))

            pos += 12

    assert len(records) == entry_count
    assert set(files) == {r[0] for r in records}

    header = bytearray(original[:data_start])
    payload = bytearray()

    old_cursor = 0

    for key, pos, start, end, length in records:

        # This writer targets contiguous, 4-byte-aligned archives.
        assert start == old_cursor
        assert end-start == ((length+3) & ~3)

        old_cursor = end

        replacement = bytes(files[key])
        old_padding = original[
            data_start+start+length:data_start+end
        ]

        new_start = len(payload)
        payload.extend(replacement)

        padding = (-len(replacement)) % 4

        if len(old_padding) == padding:
            payload.extend(old_padding)
        else:
            payload.extend(bytes([padding_byte]) * padding)

        new_end = len(payload)

        struct.pack_into(
            "<III",
            header,
            pos,
            new_start,
            new_end,
            len(replacement)
        )

    assert old_cursor == u32(fimb+8)

    struct.pack_into(
        "<I", header, 20,
        len(header) + len(payload)
    )

    struct.pack_into(
        "<I", header, 24,
        max(map(len, files.values()))
    )

    struct.pack_into(
        "<I", header, fimb+8,
        len(payload)
    )

    result = bytes(header + payload)

    assert unpack_garc(result) == files

    return result
