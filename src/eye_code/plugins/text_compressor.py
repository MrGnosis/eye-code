"""
Default text compressor using Brotli (optimized for natural language).
"""

import brotli

def compress(raw: bytes, use_ai=True):
    """
    Compress text using Brotli in text mode (quality=6).
    """
    comp = brotli.compress(raw, mode=brotli.MODE_TEXT, quality=6)
    return {
        "encoding": "brotli",
        "data": comp.hex(),
        "quality": 6,
    }


def decompress(meta: dict) -> bytes:
    """
    Reverse Brotli compression.
    """
    return brotli.decompress(bytes.fromhex(meta["data"]))
