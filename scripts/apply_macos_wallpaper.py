#!/usr/bin/env python3
"""Apply a visual-walk candidate as the macOS desktop wallpaper.

The script is dry-run by default. Pass --apply after the user has explicitly
enabled wallpaper rotation.
"""

from __future__ import annotations

import argparse
import json
import platform
import random
import subprocess
from pathlib import Path


IMAGE_SUFFIXES = {".avif", ".heic", ".jpeg", ".jpg", ".png", ".tif", ".tiff", ".webp"}


def iter_jsonl(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError as exc:
                raise SystemExit(f"{path}:{line_number}: invalid JSONL: {exc}") from exc


def entry_path(entry: dict, manifest: Path) -> Path | None:
    filename = entry.get("filename")
    if filename:
        local = manifest.parent / filename
        if local.exists():
            return local

    for key in ("ref", "source_ref", "image_ref", "path"):
        value = entry.get(key)
        if value:
            return Path(value).expanduser()

    return None


def valid_image(path: Path) -> bool:
    return path.exists() and path.is_file() and path.suffix.lower() in IMAGE_SUFFIXES


def read_dimension(path: Path, key: str) -> int:
    try:
        result = subprocess.run(
            ["sips", "-g", key, str(path)],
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
    raise SystemExit(f"Could not read {key} from {path}")


def validate_dimensions(path: Path, width: int, height: int) -> tuple[int, int]:
    actual_width = read_dimension(path, "pixelWidth")
    actual_height = read_dimension(path, "pixelHeight")
    if actual_width != width or actual_height != height:
        raise SystemExit(f"Expected {width}x{height}, got {actual_width}x{actual_height}: {path}")
    return actual_width, actual_height


def validate_file_size(path: Path, min_file_size_mb: float) -> float:
    file_size_mb = path.stat().st_size / (1024 * 1024)
    if file_size_mb < min_file_size_mb:
        raise SystemExit(f"Expected at least {min_file_size_mb:.2f}MB, got {file_size_mb:.2f}MB: {path}")
    return file_size_mb


def load_candidates(manifest: Path) -> list[Path]:
    candidates: list[Path] = []
    for entry in iter_jsonl(manifest):
        path = entry_path(entry, manifest)
        if path and valid_image(path):
            candidates.append(path.resolve())
    return candidates


def select_candidate(candidates: list[Path], mode: str, state_file: Path) -> Path:
    if not candidates:
        raise SystemExit("No valid wallpaper candidates found.")

    if mode == "random":
        return random.choice(candidates)

    if mode == "newest":
        return max(candidates, key=lambda path: path.stat().st_mtime)

    if mode == "next":
        last_path = None
        if state_file.exists():
            try:
                last_path = json.loads(state_file.read_text(encoding="utf-8")).get("last_path")
            except json.JSONDecodeError:
                last_path = None
        paths = [str(path) for path in candidates]
        if last_path in paths:
            return candidates[(paths.index(last_path) + 1) % len(candidates)]
        return candidates[0]

    return candidates[0]


def applescript_for(path: Path) -> str:
    escaped = str(path).replace("\\", "\\\\").replace('"', '\\"')
    return f'tell application "System Events" to set picture of every desktop to POSIX file "{escaped}"'


def finder_applescript_for(path: Path) -> str:
    escaped = str(path).replace("\\", "\\\\").replace('"', '\\"')
    return f'tell application "Finder" to set desktop picture to POSIX file "{escaped}"'


def current_desktop_pictures() -> list[str]:
    result = subprocess.run(
        ["osascript", "-e", 'tell application "System Events" to get picture of every desktop'],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return [item.strip() for item in result.stdout.strip().split(",") if item.strip()]


def apply_wallpaper(path: Path) -> None:
    if platform.system() != "Darwin":
        raise SystemExit("Wallpaper application is only supported on macOS.")
    subprocess.run(["osascript", "-e", applescript_for(path)], check=True)
    if str(path) in current_desktop_pictures():
        return
    subprocess.run(["osascript", "-e", finder_applescript_for(path)], check=True)
    if str(path) not in current_desktop_pictures():
        raise SystemExit(f"Wallpaper command completed, but current desktop did not update to: {path}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Dry-run or apply a visual-walk wallpaper candidate on macOS.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--image", type=Path, help="Direct image path to apply.")
    source.add_argument("--candidates-manifest", type=Path, help="wallpaper-candidates.jsonl to select from.")
    parser.add_argument("--select", choices=("next", "newest", "random"), default="next")
    parser.add_argument("--state-file", type=Path, help="Rotation state file. Defaults beside the candidate manifest.")
    parser.add_argument("--quality-gate", choices=("min-file-size", "exact-4k", "none"), default="min-file-size")
    parser.add_argument("--min-file-size-mb", type=float, default=2.0)
    parser.add_argument("--width", type=int, default=3840)
    parser.add_argument("--height", type=int, default=2160)
    parser.add_argument("--allow-non-4k", action="store_true", help="Allow applying a preview image that is not exactly 3840x2160.")
    parser.add_argument("--apply", action="store_true", help="Actually change macOS wallpaper.")
    args = parser.parse_args()

    if args.image:
        image = args.image.expanduser().resolve()
        if not valid_image(image):
            raise SystemExit(f"Not a valid image file: {image}")
        state_file = args.state_file
    else:
        manifest = args.candidates_manifest.expanduser().resolve()
        candidates = load_candidates(manifest)
        state_file = args.state_file or (manifest.parent / ".wallpaper-rotation-state.json")
        image = select_candidate(candidates, args.select, state_file)

    print(f"wallpaper_image={image}")
    print(f"osascript={applescript_for(image)}")
    if args.quality_gate == "none" or args.allow_non_4k:
        actual_width = read_dimension(image, "pixelWidth")
        actual_height = read_dimension(image, "pixelHeight")
        file_size_mb = image.stat().st_size / (1024 * 1024)
        print(f"quality_warning={actual_width}x{actual_height}; {file_size_mb:.2f}MB")
    elif args.quality_gate == "exact-4k":
        actual_width, actual_height = validate_dimensions(image, args.width, args.height)
        print(f"dimensions={actual_width}x{actual_height}")
    else:
        actual_width = read_dimension(image, "pixelWidth")
        actual_height = read_dimension(image, "pixelHeight")
        file_size_mb = validate_file_size(image, args.min_file_size_mb)
        print(f"dimensions={actual_width}x{actual_height}")
        print(f"file_size_mb={file_size_mb:.2f}")

    if not args.apply:
        print("dry_run=true")
        return 0

    apply_wallpaper(image)
    if state_file:
        state_file.write_text(json.dumps({"last_path": str(image)}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("applied=true")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
