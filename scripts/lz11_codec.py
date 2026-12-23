from collections import defaultdict, deque


def compress_lz11(data):
    data = bytes(data)
    size = len(data)

    if not 0 < size <= 0xFFFFFFFF:
        raise ValueError("Invalid input size")

    if size <= 0xFFFFFF:
        out = bytearray(b"\x11")
        out.extend(size.to_bytes(3, "little"))
    else:
        out = bytearray(b"\x11\x00\x00\x00")
        out.extend(size.to_bytes(4, "little"))

    chains = defaultdict(deque)
    pos = 0

    def remember(index):
        if index + 3 > size:
            return

        key = data[index:index + 3]
        chain = chains[key]

        while chain and index - chain[0] > 4096:
            chain.popleft()

        chain.append(index)

        while len(chain) > 128:
            chain.popleft()

    while pos < size:
        flag_pos = len(out)
        out.append(0)
        flags = 0

        for bit in range(7, -1, -1):
            if pos >= size:
                break

            best_length = 0
            best_distance = 0

            limit = min(0x10110, size - pos)

            if limit >= 3:
                key = data[pos:pos + 3]
                chain = chains.get(key, ())

                for previous in reversed(chain):
                    distance = pos - previous

                    if distance > 4096:
                        break

                    length = 3

                    while (
                        length < limit
                        and data[previous + length]
                        == data[pos + length]
                    ):
                        length += 1

                    if length > best_length:
                        best_length = length
                        best_distance = distance

                    if length == limit:
                        break

            if best_length >= 3:
                flags |= 1 << bit
                length = best_length
                disp = best_distance - 1

                if length <= 16:
                    out.extend((
                        ((length - 1) << 4) | (disp >> 8),
                        disp & 0xFF,
                    ))

                elif length <= 272:
                    n = length - 0x11

                    out.extend((
                        n >> 4,
                        ((n & 15) << 4) | (disp >> 8),
                        disp & 0xFF,
                    ))

                else:
                    n = length - 0x111

                    out.extend((
                        0x10 | (n >> 12),
                        (n >> 4) & 0xFF,
                        ((n & 15) << 4) | (disp >> 8),
                        disp & 0xFF,
                    ))

                advance = length

            else:
                out.append(data[pos])
                advance = 1

            for index in range(pos, pos + advance):
                remember(index)

            pos += advance

        out[flag_pos] = flags

    return bytes(out)
