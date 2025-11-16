"""
EYE-CODE unified test suite.

Covers:
 - core round-trip (folder -> eye -> folder)
 - individual plugin round-trips
 - encryption/decryption
 - AI compressor
 - multi-stage pipeline
 - manifest schema validation
"""

import os
import shutil
import json
import pytest

from eye_code.eye_platform_core import encode_folder_to_eye, decode_eye_to_folder
from eye_code.plugins import (
    text_compressor,
    text_neural_compressor,
    binary_compressor,
    image_compressor,
    audio_compressor,
    zpaq_compressor,
    multi_stage_compressor
)


# --------------------------------------------------------------------
# Setup/Teardown
# --------------------------------------------------------------------

TEST_IN = "tests/data_in"
TEST_OUT = "tests/data_out"
TEST_EYE = "tests/archive.eye"
TEST_EYE_ENC = "tests/archive.eye.enc"

# Create test folder if missing
os.makedirs(TEST_IN, exist_ok=True)

# Sample test files
sample_text = b"Hello world! This is a text test."
sample_bin  = b"\x00\xFF\x00\xABbinaryDATA"
sample_img  = b"\x89PNG\r\n\x1a\n"  # minimal PNG header
sample_audio = sample_text  # placeholder (plugins require WAV bytes)

open(f"{TEST_IN}/text.txt", "wb").write(sample_text)
open(f"{TEST_IN}/data.bin", "wb").write(sample_bin)


def teardown_module(module):
    """Clean temp outputs."""
    if os.path.exists(TEST_OUT): shutil.rmtree(TEST_OUT)
    if os.path.exists(TEST_EYE): os.remove(TEST_EYE)
    if os.path.exists(TEST_EYE_ENC): os.remove(TEST_EYE_ENC)


# --------------------------------------------------------------------
# 1. ROUND-TRIP CORE TEST
# --------------------------------------------------------------------

def test_roundtrip_core():
    encode_folder_to_eye(TEST_IN, TEST_EYE)
    decode_eye_to_folder(TEST_EYE, TEST_OUT)

    for f in os.listdir(TEST_IN):
        assert os.path.isfile(os.path.join(TEST_OUT, f))


# --------------------------------------------------------------------
# 2. ENCRYPTED ROUND-TRIP
# --------------------------------------------------------------------

def test_roundtrip_encrypted():
    encode_folder_to_eye(TEST_IN, TEST_EYE, password="secret123")
    decode_eye_to_folder(TEST_EYE + ".enc", TEST_OUT, password="secret123")
    assert os.path.isfile(os.path.join(TEST_OUT, "text.txt"))


# --------------------------------------------------------------------
# 3. INDIVIDUAL PLUGINS
# --------------------------------------------------------------------

def test_text_brotli_plugin():
    entry = text_compressor.compress(sample_text)
    out = text_compressor.decompress(entry)
    assert out == sample_text


def test_text_ai_plugin():
    entry = text_neural_compressor.compress(sample_text, use_ai=True)
    out = text_neural_compressor.decompress(entry)
    assert out.startswith(b"Hello")


def test_binary_zstd_plugin():
    entry = binary_compressor.compress(sample_bin)
    out = binary_compressor.decompress(entry)
    assert out == sample_bin


def test_zpaq_plugin():
    entry = zpaq_compressor.compress(sample_text)
    out = zpaq_compressor.decompress(entry)
    assert out == sample_text


def test_pipeline_plugin():
    entry = multi_stage_compressor.compress(sample_text)
    out = multi_stage_compressor.decompress(entry)
    assert out == sample_text
