"""
Binary compressor using Zstandard (excellent for executables, binaries, logs, data blobs).
"""

import zstandard as zstd

def compress(raw: bytes, use_ai=True):
    """
    Zstd is fast, powerful, and ideal for generic binary blobs.
    """
    comp = zstd.ZstdCompressor(level=3).compress(raw)
    return {
        "encoding": "zstd",
        "data": comp.hex(),
        "level": 3
    }


def decompress(meta: dict) -> bytes:
    """
    Zstd decompression.
    """
    blob = bytes.fromhex(meta["data"])
    return zstd.ZstdDecompressor().decompress(blob)
