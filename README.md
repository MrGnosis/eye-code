# EYE-CODE

**Modular AI-Augmented Compression Framework**

EYE-CODE is a next-generation compression system that combines multiple compression algorithms, AI-powered optimization, and encryption to achieve superior compression ratios across various file types.

## Features

- **Multi-Algorithm Support**: Brotli, Zstandard, ZPAQ, FLAC, WebP
- **AI-Augmented Compression**: GPT-2 tokenizer for enhanced text compression
- **Plugin Architecture**: Modular design for easy extension
- **Multi-Stage Pipelines**: Chain multiple compression algorithms
- **Encryption**: AES-GCM encryption with PBKDF2 key derivation
- **Parallel Processing**: Concurrent compression/decompression
- **Type Detection**: Automatic plugin selection based on file type

## Installation

### Prerequisites

1. Python 3.8 or higher
2. ZPAQ binary (for maximum compression)

#### Installing ZPAQ

**Linux/macOS:**
```bash
# Download from https://mattmahoney.net/dc/zpaq.html
# Or use package manager:
sudo apt-get install zpaq  # Ubuntu/Debian
brew install zpaq          # macOS
```

**Windows:**
Download from https://mattmahoney.net/dc/zpaq.html and add to PATH

### Install EYE-CODE

```bash
# Clone the repository
git clone https://github.com/yourusername/eye-code.git
cd eye-code

# Install dependencies
pip install -r requirements.txt

# Install EYE-CODE
pip install -e .
```

## Usage

### Basic Compression

```bash
# Compress a folder
eye-code compress ./my_folder output.eye

# With AI features enabled (default)
eye-code compress ./my_folder output.eye --ai

# Without AI features
eye-code compress ./my_folder output.eye --no-ai
```

### Encrypted Compression

```bash
# Compress and encrypt
eye-code compress ./my_folder output.eye --password "my_secret_password"

# This creates output.eye.enc
```

### Decompression

```bash
# Decompress
eye-code decompress output.eye ./restored_folder

# Decompress encrypted archive
eye-code decompress output.eye.enc ./restored_folder --password "my_secret_password"
```

### Force Specific Plugin

```bash
# Force ZPAQ for maximum compression
eye-code compress ./my_folder output.eye --plugin zpaq

# Force pipeline (multi-stage) compression
eye-code compress ./my_folder output.eye --plugin pipeline

# Available plugins: text, text-ai, image, audio, binary, zpaq, pipeline
```

## Plugins

### Text Compressor
- Algorithm: Brotli (text mode, quality 6)
- Best for: Plain text files
- Extension: `.txt`, `.md`, `.log`

### Text-AI Compressor
- Algorithm: GPT-2 tokenizer + Zstandard
- Best for: Source code, natural language
- Extension: `.py`, `.js`, `.java`, `.html`, `.css`

### Image Compressor
- Algorithm: WebP + Zstandard
- Best for: PNG, JPEG images
- Extension: `.png`, `.jpg`, `.jpeg`, `.webp`

### Audio Compressor
- Algorithm: FLAC (lossless)
- Best for: WAV, audio files
- Extension: `.wav`, `.mp3`, `.flac`

### Binary Compressor
- Algorithm: Zstandard level 3
- Best for: Executables, binaries
- Extension: `.exe`, `.dll`, `.bin`

### ZPAQ Compressor
- Algorithm: ZPAQ ultra mode (-m5)
- Best for: Maximum compression ratio
- Extension: `.zpaq`

### Pipeline Compressor
- Algorithm: Zstd → Brotli → ZPAQ
- Best for: Maximum compression on any file
- Use: `--plugin pipeline`

## Architecture

```
eye-code/
├── src/
│   └── eye_code/
│       ├── __init__.py
│       ├── cli.py                      # CLI interface
│       ├── eye_platform_core.py        # Core compression engine
│       ├── manifest_model.py           # Pydantic models
│       ├── security.py                 # Encryption/decryption
│       ├── utils.py                    # Utilities
│       └── plugins/
│           ├── __init__.py
│           ├── text_compressor.py
│           ├── text_neural_compressor.py
│           ├── image_compressor.py
│           ├── audio_compressor.py
│           ├── binary_compressor.py
│           ├── zpaq_compressor.py
│           ├── multi_stage_compressor.py
│           └── plugin_router.py
├── requirements.txt
├── setup.py
├── LICENSE
└── README.md
```

## Compression Ratios

Approximate compression ratios compared to original file size:

| File Type | Plugin | Typical Ratio |
|-----------|--------|---------------|
| Source Code | text-ai | 15-25% |
| Plain Text | text | 25-35% |
| Images (PNG) | image | 40-60% |
| Audio (WAV) | audio | 50-70% |
| Binary | binary | 60-80% |
| Any File | pipeline | 10-20% (best) |

## Manifest Format

EYE-CODE creates a JSON manifest containing compressed data:

```json
{
  "schema_version": 1,
  "file1.txt": {
    "type": "text",
    "encoding": "brotli",
    "data": "hexencoded...",
    "quality": 6
  },
  "script.py": {
    "type": "text-ai",
    "encoding": "gpt2+zstd",
    "data": "hexencoded...",
    "vocab_size": 50257,
    "level": 3
  }
}
```

## Security

- **Encryption**: AES-GCM (256-bit)
- **Key Derivation**: PBKDF2-HMAC-SHA256 (390,000 iterations)
- **Salt**: 16 bytes random
- **Nonce**: 12 bytes random

## Performance

- **Parallel Processing**: Utilizes ThreadPoolExecutor for concurrent operations
- **Memory Efficient**: Streams large files
- **Fast**: Optimized compression parameters

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Brotli](https://github.com/google/brotli) - Google's compression algorithm
- [Zstandard](https://facebook.github.io/zstd/) - Facebook's fast compression
- [ZPAQ](http://mattmahoney.net/dc/zpaq.html) - Matt Mahoney's maximum compression
- [Transformers](https://huggingface.co/transformers/) - Hugging Face's NLP library
- [Pillow](https://python-pillow.org/) - Python Imaging Library
- [PySoundFile](https://pysoundfile.readthedocs.io/) - Audio I/O

## Roadmap

- [ ] Recursive folder compression
- [ ] Progress bars for large operations
- [ ] Streaming compression for very large files
- [ ] Additional plugins (video, documents)
- [ ] Compression benchmarking tools
- [ ] GUI interface
- [ ] Cloud storage integration

## Support

For issues, questions, or contributions, please visit the [GitHub repository](https://github.com/yourusername/eye-code).
