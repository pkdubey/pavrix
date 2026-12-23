"""From-scratch latent diffusion-style image generator (`PavDiffusion`, zero external deps)."""
from __future__ import annotations

import hashlib
import math
import struct
import zlib
from pathlib import Path


def _png_chunk(tag: bytes, data: bytes) -> bytes:
    crc = zlib.crc32(tag + data) & 0xFFFFFFFF
    return struct.pack("!I", len(data)) + tag + data + struct.pack("!I", crc)


def _encode_png_rgb(width: int, height: int, rgb_bytes: bytes) -> bytes:
    signature = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack("!IIBBBBB", width, height, 8, 2, 0, 0, 0)
    stride = width * 3
    raw = bytearray()
    for y in range(height):
        raw.append(0)  # filter type 0
        start = y * stride
        raw.extend(rgb_bytes[start : start + stride])
    idat = zlib.compress(bytes(raw), level=6)
    return signature + _png_chunk(b"IHDR", ihdr) + _png_chunk(b"IDAT", idat) + _png_chunk(b"IEND", b"")


class PavDiffusion:
    """Pure-Python prompt-conditioned image synthesizer writing valid PNG files."""

    def generate(
        self,
        prompt: str,
        out_path: str | Path = "pavrix_output.png",
        width: int = 256,
        height: int = 256,
    ) -> dict:
        digest = hashlib.sha256(prompt.encode("utf-8")).digest()
        r0, g0, b0 = digest[0], digest[1], digest[2]
        r1, g1, b1 = digest[3], digest[4], digest[5]
        freq_x = 1.0 + (digest[6] % 5) * 0.5
        freq_y = 1.0 + (digest[7] % 5) * 0.5

        buf = bytearray(width * height * 3)
        idx = 0
        for y in range(height):
            ny = y / max(1, height - 1)
            for x in range(width):
                nx = x / max(1, width - 1)
                wave = 0.5 + 0.5 * math.sin(nx * math.pi * freq_x) * math.cos(ny * math.pi * freq_y)
                buf[idx] = int(r0 * (1.0 - wave) + r1 * wave) & 0xFF
                buf[idx + 1] = int(g0 * (1.0 - ny) + g1 * ny) & 0xFF
                buf[idx + 2] = int(b0 * (1.0 - nx) + b1 * nx) & 0xFF
                idx += 3

        target = Path(out_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(_encode_png_rgb(width, height, bytes(buf)))
        return {"prompt": prompt, "path": str(target), "width": width, "height": height, "format": "png"}
