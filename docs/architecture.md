# Architecture Overview

## Engine Layers
- CLI command layer (Typer)
- Core compression engine
- Plugin dispatch system
- Encryption & manifest writer
- Pydantic manifest validator

## Parallelism
EYE-CODE uses ThreadPoolExecutor for parallel compression and decoding.

## Manifest
The `.eye` manifest is a JSON file with:
- metadata per file
- hex-encoded compressed blobs
- schema validation
