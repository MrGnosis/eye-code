"""
ZPAQ Ultra Mode (-m5) plugin.
Provides world-class maximum compression ratios.
"""

import subprocess
import tempfile
import os

def compress(raw: bytes, use_ai=True):
    """
    Shell out to `zpaq add` using method 5 (ultra).
    """
    with tempfile.TemporaryDirectory() as tmp:
        inp = os.path.join(tmp, "in.dat")
        out = os.path.join(tmp, "out.zpaq")

        open(inp, "wb").write(raw)

        # -m5 = maximum compression
        subprocess.run(["zpaq", "add", out, inp, "-m5"], check=True)

        blob = open(out, "rb").read()

    return {
        "encoding": "zpaq",
        "data": blob.hex(),
        "method": "m5",
    }


def decompress(meta: dict) -> bytes:
    """
    Extract from a .zpaq archive.
    """
    blob = bytes.fromhex(meta["data"])

    with tempfile.TemporaryDirectory() as tmp:
        arc = os.path.join(tmp, "archive.zpaq")
        open(arc, "wb").write(blob)

        subprocess.run(["zpaq", "extract", arc], cwd=tmp, check=True)

        extracted_path = os.path.join(tmp, "in.dat")
        return open(extracted_path, "rb").read()
