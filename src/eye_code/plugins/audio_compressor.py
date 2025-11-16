"""
Audio compression plugin using FLAC (lossless).
"""

import soundfile as sf
import io

def compress(raw: bytes, use_ai=True):
    """
    WAV/PCM → FLAC transformation.
    """
    inp = io.BytesIO(raw)
    pcm, sr = sf.read(inp)

    out = io.BytesIO()
    sf.write(out, pcm, sr, format="FLAC", subtype="PCM_16")

    return {
        "encoding": "flac",
        "data": out.getvalue().hex(),
        "sr": sr
    }


def decompress(meta: dict) -> bytes:
    """
    FLAC → WAV
    """
    flac_bytes = bytes.fromhex(meta["data"])
    inp = io.BytesIO(flac_bytes)

    pcm, sr = sf.read(inp)

    out = io.BytesIO()
    sf.write(out, pcm, sr, format="WAV")
    return out.getvalue()
