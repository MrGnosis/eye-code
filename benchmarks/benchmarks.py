"""
EYE-CODE Benchmark Script
Run: python benchmarks/benchmarks.py

Outputs:
 - compression time
 - decompression time
 - original size
 - compressed size
 - ratio %
"""

import time
import os
from eye_code.eye_platform_core import encode_folder_to_eye, decode_eye_to_folder


def bench_roundtrip(folder):
    print(f"\n--- Benchmarking folder: {folder} ---")

    # Compress
    start = time.time()
    encode_folder_to_eye(folder, "bench.eye")
    ctime = time.time() - start

    # Sizes
    original_size = sum(os.path.getsize(os.path.join(folder, f)) for f in os.listdir(folder))
    compressed_size = os.path.getsize("bench.eye")

    # Decompress
    start = time.time()
    decode_eye_to_folder("bench.eye", "bench_out")
    dtime = time.time() - start

    ratio = (compressed_size / original_size) * 100

    print(f"Compression Time:   {ctime:.4f}s")
    print(f"Decompression Time: {dtime:.4f}s")
    print(f"Original Size:      {original_size/1024:.2f} KB")
    print(f"Compressed Size:    {compressed_size/1024:.2f} KB")
    print(f"Ratio:              {ratio:.2f}%")
    print("--- Done ---")


if __name__ == "__main__":
    os.makedirs("tests", exist_ok=True)
    bench_roundtrip("tests/data_in")
