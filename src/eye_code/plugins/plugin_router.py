"""
Plugin router - determines which plugin to use for a given file.
"""

import os
import mimetypes

# Initialize mimetypes
mimetypes.init()

# File extension to plugin type mapping
EXTENSION_MAP = {
    # Text files
    ".txt": "text",
    ".md": "text",
    ".rst": "text",
    ".log": "text",
    ".json": "text",
    ".xml": "text",
    ".yaml": "text",
    ".yml": "text",
    ".toml": "text",
    ".ini": "text",
    ".cfg": "text",
    ".conf": "text",

    # Source code (use text-ai for better compression)
    ".py": "text-ai",
    ".js": "text-ai",
    ".ts": "text-ai",
    ".jsx": "text-ai",
    ".tsx": "text-ai",
    ".java": "text-ai",
    ".c": "text-ai",
    ".cpp": "text-ai",
    ".h": "text-ai",
    ".hpp": "text-ai",
    ".cs": "text-ai",
    ".go": "text-ai",
    ".rs": "text-ai",
    ".rb": "text-ai",
    ".php": "text-ai",
    ".html": "text-ai",
    ".css": "text-ai",
    ".scss": "text-ai",
    ".sass": "text-ai",
    ".less": "text-ai",
    ".sql": "text-ai",
    ".sh": "text-ai",
    ".bash": "text-ai",

    # Images
    ".png": "image",
    ".jpg": "image",
    ".jpeg": "image",
    ".gif": "image",
    ".bmp": "image",
    ".tiff": "image",
    ".tif": "image",
    ".webp": "image",
    ".svg": "text",  # SVG is text-based

    # Audio
    ".wav": "audio",
    ".mp3": "audio",
    ".flac": "audio",
    ".ogg": "audio",
    ".m4a": "audio",
    ".aac": "audio",

    # Video (treat as binary)
    ".mp4": "binary",
    ".avi": "binary",
    ".mkv": "binary",
    ".mov": "binary",
    ".wmv": "binary",
    ".flv": "binary",

    # Archives (use ZPAQ for maximum compression)
    ".zip": "zpaq",
    ".tar": "zpaq",
    ".gz": "zpaq",
    ".bz2": "zpaq",
    ".xz": "zpaq",
    ".7z": "zpaq",
    ".rar": "zpaq",

    # Binaries
    ".exe": "binary",
    ".dll": "binary",
    ".so": "binary",
    ".dylib": "binary",
    ".bin": "binary",
    ".dat": "binary",

    # Documents (use pipeline for maximum compression)
    ".pdf": "pipeline",
    ".doc": "pipeline",
    ".docx": "pipeline",
    ".xls": "pipeline",
    ".xlsx": "pipeline",
    ".ppt": "pipeline",
    ".pptx": "pipeline",
}


def get_plugin_for_file(filepath: str, plugin_override: str = None, use_ai: bool = True) -> str:
    """
    Determine which plugin to use for a given file.

    Args:
        filepath: Path to the file
        plugin_override: Force use of a specific plugin (text, text-ai, image, audio, binary, zpaq, pipeline)
        use_ai: Whether AI features are enabled (affects text vs text-ai selection)

    Returns:
        Plugin type name (text, text-ai, image, audio, binary, zpaq, pipeline)
    """
    # If plugin override is specified, use it
    if plugin_override:
        return plugin_override

    # Get file extension
    _, ext = os.path.splitext(filepath.lower())

    # Look up in extension map
    if ext in EXTENSION_MAP:
        plugin_type = EXTENSION_MAP[ext]

        # If AI is disabled and plugin is text-ai, fall back to text
        if plugin_type == "text-ai" and not use_ai:
            return "text"

        return plugin_type

    # Try to determine from MIME type
    mime_type, _ = mimetypes.guess_type(filepath)
    if mime_type:
        if mime_type.startswith("text/"):
            return "text-ai" if use_ai else "text"
        elif mime_type.startswith("image/"):
            return "image"
        elif mime_type.startswith("audio/"):
            return "audio"
        elif mime_type.startswith("video/"):
            return "binary"

    # Default to binary
    return "binary"


def get_plugin_module(plugin_type: str):
    """
    Import and return the appropriate plugin module.

    Args:
        plugin_type: Plugin type (text, text-ai, image, audio, binary, zpaq, pipeline)

    Returns:
        Plugin module with compress() and decompress() functions
    """
    from eye_code.plugins import (
        text_compressor,
        text_neural_compressor,
        image_compressor,
        audio_compressor,
        binary_compressor,
        zpaq_compressor,
        multi_stage_compressor,
    )

    plugin_map = {
        "text": text_compressor,
        "text-ai": text_neural_compressor,
        "image": image_compressor,
        "audio": audio_compressor,
        "binary": binary_compressor,
        "zpaq": zpaq_compressor,
        "pipeline": multi_stage_compressor,
    }

    if plugin_type not in plugin_map:
        raise ValueError(f"Unknown plugin type: {plugin_type}")

    return plugin_map[plugin_type]
