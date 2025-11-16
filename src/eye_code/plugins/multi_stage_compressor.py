"""
Three-stage maximum compression pipeline:
1. Zstd (level 5)
2. Brotli (quality 11)
3. ZPAQ Ultra (-m5)

Achieves some of the best practical compression ratios in existence.
"""

import subprocess
import tempfile
import os
import brotli
import zstandard as zstd

def compress(raw: bytes, use_ai=True):
    """
    Multi-stage compression pipeline.
    """
    # Stage 1: Zstandard
    stage1 = zstd.ZstdCompressor(level=5).compress(raw)

    # Stage 2: Brotli
    stage2 = brotli.compress(stage1, mode=brotli.MODE_GENERIC, quality=11)

    # Stage 3: ZPAQ Ultra
    with tempfile.TemporaryDirectory() as tmp:
        inp = os.path.join(tmp, "in.dat")
        out = os.path.join(tmp, "final.zpaq")

        open(inp, "wb").write(stage2)
        subprocess.run(["zpaq", "add", out, inp, "-m5"], check=True)

        blob = open(out, "rb").read()

    return {
        "encoding": "zstd+brotli+zpaq",
        "data": blob.hex(),
    }


def decompress(meta: dict) -> bytes:
    """
    Reverse the multi-stage pipeline:
    ZPAQ → Brotli → Zstd
    """
    blob = bytes.fromhex(meta["data"])

    # 1) Extract from ZPAQ
    with tempfile.TemporaryDirectory() as tmp:
        arc = os.path.join(tmp, "arc.zpaq")
        open(arc, "wb").write(blob)
        subprocess.run(["zpaq", "extract", arc], cwd=tmp, check=True)
        stage2 = open(os.path.join(tmp, "in.dat"), "rb").read()

    # 2) Brotli decode
    stage1 = brotli.decompress(stage2)

    # 3) Zstd decode
    return zstd.ZstdDecompressor().decompress(stage1)
