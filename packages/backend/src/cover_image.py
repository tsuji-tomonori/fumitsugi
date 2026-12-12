"""同じ版に添付した静止PNGだけをカバーに指定する。"""

import base64
import binascii
import struct
import zlib

from packages.backend.src.errors import Problem

SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 250_000
MAX_SIDE = 2048
MAX_PIXELS = 2_073_600
FIXED_LENGTH = {b"sRGB": 1, b"gAMA": 4, b"cHRM": 32, b"pHYs": 9, b"tIME": 7, b"tRNS": 6}


def png_chunks(data):
    if not data.startswith(SIGNATURE) or len(data) > MAX_BYTES:
        raise ValueError
    position = len(SIGNATURE)
    for _ in range(256):
        if len(data) - position < 12:
            break
        size, kind = struct.unpack_from(">I4s", data, position)
        end = position + 12 + size
        if end > len(data):
            break
        payload = data[position + 8 : end - 4]
        if zlib.crc32(kind + payload) != struct.unpack_from(">I", data, end - 4)[0]:
            break
        yield kind, payload
        if kind == b"IEND" and end == len(data) and not payload:
            return
        if kind == b"IEND":
            break
        position = end
    raise ValueError


def png_size(data):
    chunks = png_chunks(data)
    kind, header = next(chunks)
    if kind != b"IHDR" or len(header) != 13:
        raise ValueError
    width, height, depth, mode, compression, filtering, interlace = struct.unpack(">IIBBBBB", header)
    channels = {2: 3, 6: 4}.get(mode)
    if (
        not channels
        or depth != 8
        or compression
        or filtering
        or interlace
        or not 1 <= width <= MAX_SIDE
        or not 1 <= height <= MAX_SIDE
        or width * height > MAX_PIXELS
    ):
        raise ValueError
    compressed = bytearray()
    seen = set()
    started_data = False
    after_data = False
    for kind, payload in chunks:
        if kind == b"IDAT":
            if after_data:
                raise ValueError
            started_data = True
            compressed.extend(payload)
        elif kind != b"IEND":
            after_data |= started_data
            if kind == b"tEXt" and 1 <= len(payload) <= 4096:
                continue
            if (
                kind in seen
                or (
                    len(payload) != FIXED_LENGTH.get(kind)
                    and not (kind == b"PLTE" and 3 <= len(payload) <= 768 and len(payload) % 3 == 0)
                )
                or kind == b"tRNS"
                and mode != 2
            ):
                raise ValueError
            seen.add(kind)
    row = 1 + channels * width
    decoder = zlib.decompressobj()
    decoded = decoder.decompress(compressed, row * height + 1)
    if (
        len(decoded) != row * height
        or not decoder.eof
        or decoder.unused_data
        or any(decoded[i] > 4 for i in range(0, len(decoded), row))
    ):
        raise ValueError
    return width, height


def revision_object(values):
    body = {key: values[key] for key in ("sections", "attachments")}
    if (name := values.get("cover_attachment")) is None:
        return body
    matches = [item for item in body["attachments"] if item["name"] == name]
    if len(matches) != 1 or not name.casefold().endswith(".png"):
        raise Problem(422, "カバーはこの版に添付するPNGファイルから選択してください。")
    try:
        data = base64.b64decode(matches[0]["data"], validate=True)
        width, height = png_size(data)
    except (ValueError, binascii.Error, zlib.error, StopIteration) as exc:
        raise Problem(
            422, "カバーは250 KB以内の静止PNG（最大2048ピクセル・約207万画素）を指定してください。"
        ) from exc
    body["cover"] = {"name": name, "media_type": "image/png", "size": len(data), "width": width, "height": height}
    return body
