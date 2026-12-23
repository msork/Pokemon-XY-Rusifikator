from dataclasses import dataclass
import struct

from PIL import Image
import texture2ddecoder


FORMATS = {
    0x07: ("RGB5A1", 16),
    0x08: ("RGBA4", 16),
    0x09: ("RGBA8", 32),
    0x0A: ("ETC1", 4),
    0x0B: ("ETC1A4", 8),
}

FORMATS[0x03] = ("LA8", 16)


def next_pow2(n):
    return 1 << (n - 1).bit_length()


@dataclass(frozen=True)
class BCLIMHeader:
    width: int
    height: int
    storage_width: int
    storage_height: int
    format: int
    orientation: int
    alignment: int
    data_size: int


def parse_header(data):
    if len(data) < 40:
        raise ValueError("Truncated BCLIM")

    footer = data[-40:]

    if footer[:4] != b"CLIM":
        raise ValueError("Missing CLIM magic")

    if footer[20:24] != b"imag":
        raise ValueError("Missing imag magic")

    bom, header_size = struct.unpack_from(
        "<HH", footer, 4
    )

    total_size = struct.unpack_from(
        "<I", footer, 12
    )[0]

    width, height = struct.unpack_from(
        "<HH", footer, 28
    )

    fmt = footer[32]
    orientation = footer[33]

    alignment = struct.unpack_from(
        "<H", footer, 34
    )[0]

    data_size = struct.unpack_from(
        "<I", footer, 36
    )[0]

    if bom != 0xFEFF or header_size != 20:
        raise ValueError("Unsupported CLIM header")

    if total_size != len(data):
        raise ValueError("Invalid total size")

    if data_size != len(data) - 40:
        raise ValueError("Invalid pixel data size")

    if not (0 < width <= 4096 and
            0 < height <= 4096):
        raise ValueError("Invalid dimensions")

    if fmt not in FORMATS:
        raise ValueError(
            f"Unsupported format: {fmt:#04x}"
        )

    if orientation != 0:
        raise ValueError(
            f"Unsupported orientation: {orientation}"
        )

    minimum = 16 if fmt in (10, 11) else 8

    sw = max(minimum, next_pow2(width))
    sh = max(minimum, next_pow2(height))

    expected = sw * sh * FORMATS[fmt][1] // 8

    if data_size != expected:
        raise ValueError(
            f"Expected {expected} pixel bytes, "
            f"received {data_size}"
        )

    return BCLIMHeader(
        width, height, sw, sh,
        fmt, orientation, alignment, data_size
    )


def morton_xy(i):
    x = (
        (i & 1)
        | ((i >> 1) & 2)
        | ((i >> 2) & 4)
    )

    y = (
        ((i >> 1) & 1)
        | ((i >> 2) & 2)
        | ((i >> 3) & 4)
    )

    return x, y


def expand5(v):
    return (v * 255 + 15) // 31


def decode_pixel(raw, offset, fmt):

    if fmt == 0x03:
        a = raw[offset]
        l = raw[offset + 1]
        return (l, l, l, a)

    if fmt == 0x09:
        a, b, g, r = raw[offset:offset + 4]
        return r, g, b, a

    v = int.from_bytes(
        raw[offset:offset + 2], "little"
    )

    if fmt == 0x08:
        return (
            ((v >> 12) & 15) * 17,
            ((v >> 8) & 15) * 17,
            ((v >> 4) & 15) * 17,
            (v & 15) * 17,
        )

    if fmt == 0x07:
        return (
            expand5((v >> 11) & 31),
            expand5((v >> 6) & 31),
            expand5((v >> 1) & 31),
            255 if v & 1 else 0,
        )

    raise ValueError("Unsupported raw format")


def decode_uncompressed(raw, header):
    sw = header.storage_width
    sh = header.storage_height
    fmt = header.format

    stride = FORMATS[fmt][1] // 8

    image = Image.new("RGBA", (sw, sh))
    pixels = image.load()

    offset = 0

    for ty in range(0, sh, 8):
        for tx in range(0, sw, 8):
            for i in range(64):
                x, y = morton_xy(i)

                pixels[tx + x, ty + y] = (
                    decode_pixel(raw, offset, fmt)
                )

                offset += stride

    assert offset == len(raw)

    return image


def decode_etc(raw, header):
    sw = header.storage_width
    sh = header.storage_height

    has_alpha = header.format == 0x0B

    image = Image.new("RGBA", (sw, sh))
    pixels = image.load()

    offset = 0

    for ty in range(0, sh, 8):
        for tx in range(0, sw, 8):
            for block in range(4):
                bx = tx + (block & 1) * 4
                by = ty + (block >> 1) * 4

                if has_alpha:
                    alpha = int.from_bytes(
                        raw[offset:offset + 8],
                        "little"
                    )
                    offset += 8
                else:
                    alpha = 0xFFFFFFFFFFFFFFFF

                # Nintendo stores ETC colour words
                # in little-endian byte order.
                colour = raw[offset:offset + 8][::-1]
                offset += 8

                decoded = texture2ddecoder.decode_etc1(
                    colour, 4, 4
                )

                assert len(decoded) == 64

                for y in range(4):
                    for x in range(4):
                        p = (y * 4 + x) * 4

                        b, g, r, _ = decoded[p:p + 4]

                        a = (
                            (alpha >> (4 * (x * 4 + y)))
                            & 15
                        ) * 17

                        pixels[bx + x, by + y] = (
                            r, g, b, a
                        )

    assert offset == len(raw)

    return image


def decode_bclim(data, crop=True):
    header = parse_header(data)
    raw = data[:-40]

    if header.format in (0x0A, 0x0B):
        image = decode_etc(raw, header)
    else:
        image = decode_uncompressed(raw, header)

    if crop:
        image = image.crop((
            0, 0, header.width, header.height
        ))

    return image


def encode_pixel(pixel, fmt):

    if fmt == 0x03:
        r, g, b, a = pixel
        l = (299*r + 587*g + 114*b + 500) // 1000
        return bytes((a, l))

    r, g, b, a = pixel

    if fmt == 0x09:
        return bytes((a, b, g, r))

    if fmt == 0x08:
        v = (
            ((r * 15 + 127) // 255) << 12
            | ((g * 15 + 127) // 255) << 8
            | ((b * 15 + 127) // 255) << 4
            | ((a * 15 + 127) // 255)
        )

        return v.to_bytes(2, "little")

    if fmt == 0x07:
        v = (
            ((r * 31 + 127) // 255) << 11
            | ((g * 31 + 127) // 255) << 6
            | ((b * 31 + 127) // 255) << 1
            | int(a >= 128)
        )

        return v.to_bytes(2, "little")

    raise ValueError(
        f"Unsupported encoding: {fmt:#04x}"
    )


def _encode_la8(image, original):
    header = parse_header(original)

    assert header.format == 3

    image = image.convert("RGBA")

    assert image.size == (
        header.width, header.height
    )

    pixels = image.load()
    output = bytearray(original)

    offset = 0

    for ty in range(0, header.storage_height, 8):
        for tx in range(0, header.storage_width, 8):
            for i in range(64):

                x, y = morton_xy(i)

                x += tx
                y += ty

                if x < header.width and y < header.height:

                    r, g, b, a = pixels[x, y]

                    assert r == g == b

                    output[offset:offset + 2] = bytes(
                        (a, r)
                    )

                offset += 2

    assert offset == header.data_size
    assert output[-40:] == original[-40:]
    assert len(output) == len(original)

    return bytes(output)

def encode_bclim(image, original):
    if parse_header(original).format == 3:
        return _encode_la8(image, original)

    header = parse_header(original)

    if header.format not in (7, 8, 9):
        raise ValueError(
            "Compressed encoding is not supported"
        )

    image = image.convert("RGBA")

    if image.size != (
        header.width, header.height
    ):
        raise ValueError(
            "Replacement dimensions must match original"
        )

    sw = header.storage_width
    sh = header.storage_height

    stride = FORMATS[header.format][1] // 8

    # Preserve the original padding and footer.
    output = bytearray(original)

    pixels = image.load()

    offset = 0

    for ty in range(0, sh, 8):
        for tx in range(0, sw, 8):
            for i in range(64):
                x, y = morton_xy(i)

                x += tx
                y += ty

                if x < header.width and y < header.height:
                    output[offset:offset + stride] = (
                        encode_pixel(
                            pixels[x, y],
                            header.format
                        )
                    )

                offset += stride

    assert offset == header.data_size
    assert len(output) == len(original)
    assert output[-40:] == original[-40:]

    return bytes(output)
