"""
AI-augmented text compressor:
1. Tokenize text using GPT-2 BPE tokenizer
2. Pack token IDs into bytes
3. Compress packed token stream with Zstandard

This often produces better ratios than Brotli/Zstd on natural language.
"""

import zstandard as zstd
from transformers import GPT2TokenizerFast

# Load GPT-2 tokenizer once for efficiency
_tokenizer = GPT2TokenizerFast.from_pretrained("gpt2")

def compress(raw: bytes, use_ai=True):
    if use_ai:
        # Decode bytes → text
        text = raw.decode("utf-8", errors="ignore")

        # Convert to token IDs
        token_ids = _tokenizer.encode(text)

        # Pack token IDs as 2 bytes each
        packed = bytearray()
        for tid in token_ids:
            packed += tid.to_bytes(2, "little")

        # Compress with Zstandard
        comp = zstd.ZstdCompressor(level=3).compress(bytes(packed))

        return {
            "encoding": "gpt2+zstd",
            "data": comp.hex(),
            "vocab_size": _tokenizer.vocab_size,
            "level": 3
        }

    # Fallback if AI disabled
    import zlib
    comp = zlib.compress(raw)
    return {"encoding": "zlib", "data": comp.hex()}


def decompress(meta: dict) -> bytes:
    """
    Reverse the AI compression:
    1. Zstd decompress
    2. Unpack token IDs
    3. Decode via GPT-2 tokenizer
    """
    if meta["encoding"].startswith("gpt2+zstd"):
        packed = zstd.ZstdDecompressor().decompress(bytes.fromhex(meta["data"]))

        # Reconstruct token IDs
        token_ids = [
            int.from_bytes(packed[i:i+2], "little")
            for i in range(0, len(packed), 2)
        ]

        # Convert back to text
        text = _tokenizer.decode(token_ids, clean_up_tokenization_spaces=True)
        return text.encode("utf-8")

    # fallback
    import zlib
    return zlib.decompress(bytes.fromhex(meta["data"]))
