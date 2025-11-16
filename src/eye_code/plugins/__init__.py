"""
Plugin package for EYE-CODE.

Each plugin must expose:
    def compress(raw: bytes, use_ai: bool) -> dict
    def decompress(meta: dict) -> bytes

The plugin must return a dict containing:
    {
        "encoding": "<codec-name>",
        "data": "<hex-string>"
        ...
    }
"""
