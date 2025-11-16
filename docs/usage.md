# Usage Guide

## Compress a folder

```bash
eye-code compress ./folder archive.eye
```

## Encrypt during compression

```bash
eye-code compress ./folder safe.eye -p "password123"
```

## Decompress

```bash
eye-code decompress safe.eye.enc ./restored -p "password123"
```

## Force a plugin

```bash
eye-code compress ./folder archive.eye --plugin zpaq
```
