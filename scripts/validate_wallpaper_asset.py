#!/usr/bin/env python3
"""Validate that a wallpaper asset is usable as a product frame."""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path


def read_dimension(image: Path, key: str) -> int:
    try:
        result = subprocess.run(
            ["sips", "-g", key, str(image)],
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except FileNotFoundError:
        raise SystemExit("sips not found: image validation requires macOS (sips).") from None
    for line in result.stdout.splitlines():
        line = line.strip()
        prefix = f"{key}:"
        if line.startswith(prefix):
            return int(line.removeprefix(prefix).strip())
    raise SystemExit(f"Could not read {key} from {image}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate wallpaper file size and/or exact pixel dimensions.")
    parser.add_argument("--image", required=True, type=Path)
    parser.add_argument("--gate", choices=("min-file-size", "exact-4k", "both"), default="min-file-size")
    parser.add_argument("--min-file-size-mb", type=float, default=2.0)
    parser.add_argument("--width", type=int, default=3840)
    parser.add_argument("--height", type=int, default=2160)
    args = parser.parse_args()

    image = args.image.expanduser().resolve()
    if not image.exists():
        raise SystemExit(f"Image does not exist: {image}")

    width = read_dimension(image, "pixelWidth")
    height = read_dimension(image, "pixelHeight")
    file_size_mb = image.stat().st_size / (1024 * 1024)
    print(f"{image}\t{width}x{height}\t{file_size_mb:.2f}MB")

    if args.gate in {"min-file-size", "both"} and file_size_mb < args.min_file_size_mb:
        raise SystemExit(f"Expected at least {args.min_file_size_mb:.2f}MB, got {file_size_mb:.2f}MB")

    if args.gate in {"exact-4k", "both"} and (width != args.width or height != args.height):
        raise SystemExit(f"Expected {args.width}x{args.height}, got {width}x{height}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
