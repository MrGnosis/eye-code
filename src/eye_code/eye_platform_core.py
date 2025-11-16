"""
EYE-CODE CORE ENGINE
--------------------

This module powers the entire compression system.

Responsibilities:
- auto-select plugins based on file extension
- allow plugin override (--plugin)
- parallel encode/decode
- AES-GCM encryption support
- Pydantic manifest validation
- safe hex-encoding for all binary blobs
"""

import os
import json
import importlib
import concurrent.futures
from typing import Dict, Any

from eye_code.manifest_model import Manifest
from eye_code.security import encrypt, decrypt
from eye_code.utils import read_file, write_file


# -----------------------------------------------------------
# PLUGIN REGISTRY
# -----------------------------------------------------------

PLUGINS = {
    "text": "eye_code.plugins.text_compressor",
    "text-ai": "eye_code.plugins.text_neural_compressor",
    "image": "eye_code.plugins.image_compressor",
    "audio": "eye_code.plugins.audio_compressor",
    "binary": "eye_code.plugins.binary_compressor",
    "zpaq": "eye_code.plugins.zpaq_compressor",
    "pipeline": "eye_code.plugins.multi_stage_compressor",
}

EXTENSIONS = {
    ".txt": "text",
    ".md": "text",
    ".rtf": "text",

    ".jpg": "image",
    ".jpeg": "image",
    ".png": "image",
    ".webp": "image",

    ".wav": "audio",
    ".mp3": "audio",
    ".flac": "audio",

    ".bin": "binary",
    ".exe": "binary",
    ".dll": "binary",

    ".zpaq": "zpaq"
}


# -----------------------------------------------------------
# INTERNAL: Plugin loader
# -----------------------------------------------------------

def _load_plugin(plugin_key: str):
    """
    Import a plugin module dynamically and return (compress, decompress).
    """
    module = importlib.import_module(PLUGINS[plugin_key])
    return module.compress, module.decompress


# -----------------------------------------------------------
# ENCODING LOGIC
# -----------------------------------------------------------

def encode_folder_to_eye(
    in_folder: str,
    out_eye: str,
    use_ai: bool = True,
    password: str = None,
    plugin_override: str = None
) -> str:
    """
    Compress all files in the input folder into an EYE-CODE manifest.

    - Each file is compressed via the appropriate plugin.
    - Plugin selection can be forced with --plugin.
    - The final JSON manifest can be optionally encrypted.
    """

    manifest: Dict[str, Any] = {}

    # Get list of files (non-recursive for simplicity; recursive version available)
    file_paths = [
        os.path.join(in_folder, f)
        for f in os.listdir(in_folder)
        if os.path.isfile(os.path.join(in_folder, f))
    ]

    def _encode(path: str):
        filename = os.path.basename(path)
        ext = os.path.splitext(path)[1].lower()

        # Choose plugin via override OR extension
        plugin_key = plugin_override or EXTENSIONS.get(ext)

        if not plugin_key:
            return filename, {"error": "unsupported file type"}

        compress, _ = _load_plugin(plugin_key)

        raw_bytes = read_file(path)
        result = compress(raw_bytes, use_ai=use_ai)

        return filename, {"type": plugin_key, **result}

    # Parallel encoding
    with concurrent.futures.ThreadPoolExecutor() as executor:
        for filename, entry in executor.map(_encode, file_paths):
            manifest[filename] = entry

    # Write JSON manifest
    with open(out_eye, "w") as f:
        json.dump(manifest, f, indent=2)

    # Optional AES-GCM encryption
    if password:
        original_bytes = read_file(out_eye)
        encrypted_bytes = encrypt(original_bytes, password)
        encrypted_path = out_eye + ".enc"

        write_file(encrypted_path, encrypted_bytes)
        os.remove(out_eye)

        return encrypted_path

    return out_eye


# -----------------------------------------------------------
# DECODING LOGIC
# -----------------------------------------------------------

def decode_eye_to_folder(
    in_eye: str,
    out_folder: str,
    password: str = None
) -> str:
    """
    Decode an EYE-CODE manifest back to its original files.
    - If the file is encrypted (.enc), decrypt it first.
    - Validate manifest structure using Pydantic.
    """

    # Decrypt if necessary
    if password:
        encrypted_bytes = read_file(in_eye)
        decrypted_bytes = decrypt(encrypted_bytes, password)
        temp_dec = in_eye + ".dec"
        write_file(temp_dec, decrypted_bytes)
        in_eye = temp_dec

    # Load manifest JSON
    raw_json = json.load(open(in_eye, "r"))

    # Validate structure with Pydantic Manifest
    manifest = Manifest.parse_obj(raw_json).__root__

    os.makedirs(out_folder, exist_ok=True)

    def _decode(item):
        filename, metadata = item
        plugin_key = metadata["type"]

        _, decompress = _load_plugin(plugin_key)

        restored_bytes = decompress(metadata)
        write_file(os.path.join(out_folder, filename), restored_bytes)

        return filename

    # Parallel decode
    with concurrent.futures.ThreadPoolExecutor() as executor:
        list(executor.map(_decode, manifest.items()))

    return out_folder
