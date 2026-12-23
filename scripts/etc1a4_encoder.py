import numpy as np
import texture2ddecoder

from bclim_codec import parse_header, decode_bclim

INF = 1 << 29

MODIFIERS = np.array([
    [2, 8, -2, -8],
    [5, 17, -5, -17],
    [9, 29, -9, -29],
    [13, 42, -13, -42],
    [18, 60, -18, -60],
    [24, 80, -24, -80],
    [33, 106, -33, -106],
    [47, 183, -47, -183],
], dtype=np.int32)

Y, X = np.indices((4, 4))


def make_palettes(bits):
    n = 1 << bits

    codes = np.indices(
        (n, n, n), dtype=np.int32
    ).reshape(3, -1).T

    if bits == 4:
        base = codes * 17
    else:
        base = (codes << 3) | (codes >> 2)

    palettes = np.clip(
        base[:, None, None, :]
        + MODIFIERS[None, :, :, None],
        0, 255
    ).astype(np.int32)

    return codes, palettes


PALETTES = {
    bits: make_palettes(bits)
    for bits in (4, 5)
}


def decode_word(word):
    decoded = texture2ddecoder.decode_etc1(
        int(word).to_bytes(8, "big"),
        4, 4
    )

    bgra = np.frombuffer(
        decoded, dtype=np.uint8
    ).reshape(4, 4, 4)

    return bgra[:, :, [2, 1, 0]].copy()


def pack_selectors(selectors):
    word = 0

    for y in range(4):
        for x in range(4):
            k = x * 4 + y
            s = int(selectors[y, x])

            word |= (s & 1) << k
            word |= ((s >> 1) & 1) << (16 + k)

    return word


def pack_word(q0, q1, t0, t1, diff, flip, selectors):
    word = (
        (int(t0) << 37)
        | (int(t1) << 34)
        | (int(diff) << 33)
        | (int(flip) << 32)
    )

    for a, b, shift in zip(q0, q1, (56, 48, 40)):
        a, b = int(a), int(b)

        if diff:
            delta = b - a
            assert -4 <= delta <= 3

            word |= a << (shift + 3)
            word |= (delta & 7) << shift

        else:
            word |= a << (shift + 4)
            word |= b << shift

    return word | pack_selectors(selectors)


def get_split(flip):
    first = Y < 2 if flip else X < 2
    return first, ~first


def fit_half(target, locked, bits):
    codes, palettes = PALETTES[bits]

    flat = palettes.reshape(-1, 4, 3)

    candidates = np.arange(len(flat))

    # Eliminate palettes that cannot reproduce
    # every protected RGB value exactly.
    for pixel in np.unique(target[locked], axis=0):
        colors = flat[candidates]

        valid = np.any(
            np.all(colors == pixel, axis=2),
            axis=1
        )

        candidates = candidates[valid]

        if not len(candidates):
            break

    scores = np.full(len(flat), INF, dtype=np.int32)

    if len(candidates):
        colors = flat[candidates]

        r = colors[:, :, 0]
        g = colors[:, :, 1]
        b = colors[:, :, 2]

        total = np.zeros(
            len(candidates), dtype=np.int32
        )

        pixels, counts = np.unique(
            target[~locked],
            axis=0,
            return_counts=True
        )

        for pixel, count in zip(pixels, counts):
            error = (
                (r - int(pixel[0])) ** 2
                + (g - int(pixel[1])) ** 2
                + (b - int(pixel[2])) ** 2
            )

            total += error.min(axis=1) * int(count)

        scores[candidates] = total

    scores = scores.reshape(len(codes), 8)

    tables = scores.argmin(axis=1)

    best = scores[
        np.arange(len(codes)), tables
    ]

    return best, tables


def compatible_minimum(costs):
    # Differential mode restricts the second base
    # to [-4, +3] relative to the first base.
    result = costs.reshape(32, 32, 32)

    for axis in range(3):
        padding = [(0, 0)] * 3
        padding[axis] = (4, 3)

        padded = np.pad(
            result,
            padding,
            constant_values=INF
        )

        best = np.full_like(result, INF)

        for shift in range(8):
            region = [slice(None)] * 3
            region[axis] = slice(shift, shift + 32)

            np.minimum(
                best, padded[tuple(region)],
                out=best
            )

        result = best

    return result.ravel()


def choose_bases(cost0, cost1, bits):
    if bits == 4:
        a = int(cost0.argmin())
        b = int(cost1.argmin())

        if cost0[a] >= INF or cost1[b] >= INF:
            return None

        return a, b

    minimum = compatible_minimum(cost1)

    combined = cost0.astype(np.int64) + minimum

    a = int(combined.argmin())

    if cost0[a] >= INF or minimum[a] >= INF:
        return None

    q = np.array(np.unravel_index(a, (32, 32, 32)))

    low = np.maximum(q - 4, 0)
    high = np.minimum(q + 4, 32)

    region = cost1.reshape(32, 32, 32)[
        tuple(slice(int(l), int(h))
              for l, h in zip(low, high))
    ]

    local = np.array(
        np.unravel_index(region.argmin(), region.shape)
    )

    q1 = local + low

    b = int(np.ravel_multi_index(
        tuple(q1), (32, 32, 32)
    ))

    return a, b


def original_palette_candidate(word, target, locked):
    upper = word & 0xFFFFFFFF00000000

    possibilities = []

    for s in range(4):
        selectors = np.full(
            (4, 4), s, dtype=np.uint8
        )

        possibilities.append(decode_word(
            upper | pack_selectors(selectors)
        ))

    colors = np.stack(
        possibilities, axis=2
    ).astype(np.int32)

    errors = (
        (colors - target[:, :, None, :]) ** 2
    ).sum(axis=3)

    selectors = errors.argmin(axis=2)

    # Preserve original selectors for protected pixels.
    for y, x in zip(*np.where(locked)):
        k = int(x * 4 + y)

        selectors[y, x] = (
            ((word >> k) & 1)
            | (((word >> (16 + k)) & 1) << 1)
        )

    return upper | pack_selectors(selectors)


def encode_block(word, target, locked):
    target = target.astype(np.int32)
    before = decode_word(word)

    best_word = word

    def evaluate(candidate):
        decoded = decode_word(candidate)

        assert np.array_equal(
            decoded[locked], before[locked]
        ), "Protected ETC1 pixel changed"

        return int((
            (decoded.astype(np.int32) - target) ** 2
        ).sum())

    best_error = evaluate(best_word)

    fallback = original_palette_candidate(
        word, target, locked
    )

    error = evaluate(fallback)

    if error < best_error:
        best_word, best_error = fallback, error

    for flip in (0, 1):
        split = get_split(flip)

        for bits in (4, 5):
            codes, palettes = PALETTES[bits]

            cost0, tables0 = fit_half(
                target[split[0]],
                locked[split[0]],
                bits
            )

            cost1, tables1 = fit_half(
                target[split[1]],
                locked[split[1]],
                bits
            )

            pair = choose_bases(cost0, cost1, bits)

            if pair is None:
                continue

            a, b = pair

            if int(cost0[a]) + int(cost1[b]) >= best_error:
                continue

            t0 = int(tables0[a])
            t1 = int(tables1[b])

            selectors = np.zeros(
                (4, 4), dtype=np.uint8
            )

            for region, endpoint, table in (
                (split[0], a, t0),
                (split[1], b, t1),
            ):
                palette = palettes[endpoint, table]

                errors = (
                    (
                        target[region][:, None, :]
                        - palette[None, :, :]
                    ) ** 2
                ).sum(axis=2)

                selectors[region] = errors.argmin(axis=1)

            candidate = pack_word(
                codes[a], codes[b], t0, t1,
                bits == 5, flip, selectors
            )

            error = evaluate(candidate)

            assert error == int(cost0[a]) + int(cost1[b])

            if error < best_error:
                best_word, best_error = candidate, error

    return best_word


def self_test():
    selectors = (X + 2 * Y) % 4

    for bits in (4, 5):
        codes, palettes = PALETTES[bits]
        n = 1 << bits

        q0 = (6, 9, 10)
        q1 = (8, 7, 9)

        a = np.ravel_multi_index(q0, (n, n, n))
        b = np.ravel_multi_index(q1, (n, n, n))

        for flip in (0, 1):
            word = pack_word(
                q0, q1, 2, 5,
                bits == 5, flip, selectors
            )

            expected = np.zeros(
                (4, 4, 3), dtype=np.uint8
            )

            first, second = get_split(flip)

            expected[first] = palettes[
                a, 2, selectors[first]
            ]

            expected[second] = palettes[
                b, 5, selectors[second]
            ]

            assert np.array_equal(
                decode_word(word), expected
            )

    print("ETC1 bit layout and selector tests: PASS")


def encode_etc1a4(image, original, allowed):
    header = parse_header(original)

    assert header.format == 11

    image = np.array(image.convert("RGBA"))
    allowed = np.asarray(allowed, dtype=bool)

    h, w = header.height, header.width
    sw, sh = header.storage_width, header.storage_height

    assert image.shape == (h, w, 4)
    assert allowed.shape == (h, w)

    before = np.array(
        decode_bclim(original, crop=False)
    )

    desired = before.copy()
    desired[:h, :w] = image

    assert np.array_equal(
        before[:, :, 3], desired[:, :, 3]
    )

    padded_allowed = np.zeros((sh, sw), dtype=bool)
    padded_allowed[:h, :w] = allowed

    active = np.any(before != desired, axis=2)

    assert not np.any(active & ~padded_allowed)

    output = bytearray(original)

    offset = 0
    edited = 0
    considered = 0

    for ty in range(0, sh, 8):
        for tx in range(0, sw, 8):
            for block in range(4):
                bx = tx + (block & 1) * 4
                by = ty + (block >> 1) * 4

                region = np.s_[by:by+4, bx:bx+4]

                changed = active[region]

                if changed.any():
                    considered += 1

                    old_word = int.from_bytes(
                        original[offset+8:offset+16],
                        "little"
                    )

                    new_word = encode_block(
                        old_word,
                        desired[region][:, :, :3],
                        ~changed
                    )

                    if new_word != old_word:
                        output[offset+8:offset+16] = (
                            new_word.to_bytes(8, "little")
                        )

                        edited += 1

                    if considered % 32 == 0:
                        print(
                            "Processed blocks:",
                            considered,
                            flush=True
                        )

                offset += 16

    assert offset == header.data_size

    assert output[-40:] == original[-40:]
    assert len(output) == len(original)

    # Verify original alpha payloads.
    for offset in range(0, header.data_size, 16):
        assert output[offset:offset+8] == (
            original[offset:offset+8]
        )

    after = np.array(
        decode_bclim(bytes(output), crop=False)
    )

    differences = np.any(before != after, axis=2)

    assert not np.any(differences & ~active)

    assert np.array_equal(
        before[:, :, 3], after[:, :, 3]
    )

    print("Blocks considered:", considered)
    print("Blocks modified:", edited)
    print("Protected pixel changes: 0")
    print("Alpha payload preservation: PASS")
    print("Padding preservation: PASS")
    print("Footer preservation: PASS")

    return bytes(output)


if __name__ == "__main__":
    self_test()
