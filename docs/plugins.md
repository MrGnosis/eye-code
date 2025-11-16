# Plugin System

EYE-CODE supports multiple compression plugins:

- **text** → Brotli
- **text-ai** → GPT-2 tokenizer + Zstd
- **binary** → Zstd
- **image** → WebP → Zstd
- **audio** → FLAC
- **zpaq** → ZPAQ ultra mode
- **pipeline** → Zstd → Brotli → ZPAQ

To add new plugins, create a Python module in:

```
src/eye_code/plugins/
```

with:

```python
def compress(raw: bytes, use_ai: bool) -> dict
def decompress(meta: dict) -> bytes
```
