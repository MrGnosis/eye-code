# EYE-CODE Documentation

EYE-CODE is a modular, AI-augmented compression framework by **MrGnosis**.

---

## Features

- Multi-plugin architecture
- AI-powered text compression (GPT-2 tokenizer + Zstd)
- ZPAQ ultra compression
- Multi-stage pipelines
- AES-GCM encryption
- Pydantic manifest validation
- Parallel compression/decompression
- CLI (Typer)

---

## Quick Start

```bash
pip install -r requirements.txt
eye-code compress folder out.eye
eye-code decompress out.eye output_folder
```

See usage.md for full CLI documentation.
