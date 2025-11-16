"""
Image compression plugin:
1. Convert to WebP (lossy/lossless)
2. Compress WebP bytes with Zstandard

Provides excellent ratios for PNG/JPEG inputs.
"""

from PIL import Image
import io
import zstandard as zstd

def compress(raw: bytes, use_ai=True):
    """
    Convert image to WebP (quality=80), then Zstd-compress it.
    """
    img = Image.open(io.BytesIO(raw)).convert("RGB")

    # Encode to WebP
    buf = io.BytesIO()
    img.save(buf, format="WEBP", quality=80, method=6)
    webp_bytes = buf.getvalue()

    # Zstd compress WebP
    comp = zstd.ZstdCompressor(level=3).compress(webp_bytes)

    return {
        "encoding": "webp+zstd",
        "data": comp.hex(),
        "quality": 80,
        "level": 3,
    }


def decompress(meta: dict) -> bytes:
    """
    Return WebP image bytes (caller writes to file as-is).
    """
    blob = bytes.fromhex(meta["data"])
    return zstd.ZstdDecompressor().decompress(blob)
