#!/usr/bin/env python3
"""Copy selected visual-walk frames into a wallpaper candidate folder.

This never changes the system wallpaper. It only copies files and writes a
candidate manifest.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path


def iter_manifest(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError as exc:
                raise SystemExit(f"{path}:{line_number}: invalid JSONL: {exc}") from exc


def score(entry: dict, score_keys: list[str]) -> int:
    scores = entry.get("score_self") or {}
    return sum(int(scores.get(key, 0)) for key in score_keys)


def image_ref(entry: dict) -> Path:
    for key in ("ref", "source_ref", "image_ref", "path"):
        value = entry.get(key)
        if value:
            return Path(value).expanduser()
    return Path("")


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


def dimensions_match(path: Path, width: int, height: int) -> bool:
    return read_dimension(path, "pixelWidth") == width and read_dimension(path, "pixelHeight") == height


def file_size_matches(path: Path, min_file_size_mb: float) -> bool:
    return path.stat().st_size >= min_file_size_mb * 1024 * 1024


def main() -> int:
    parser = argparse.ArgumentParser(description="Collect visual-walk wallpaper candidates without changing desktop settings.")
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument(
        "--score-keys",
        nargs="+",
        default=[
            "continuity",
            "time_fit",
            "human_warmth",
            "companion_feel",
            "scene_variety",
            "pleasantness",
            "wallpaper_fit",
            "route_plausibility",
        ],
        help="score_self keys to sum when selecting candidates.",
    )
    parser.add_argument("--min-total-score", type=int, default=28)
    parser.add_argument("--quality-gate", choices=("min-file-size", "exact-4k", "none"), default="min-file-size")
    parser.add_argument("--min-file-size-mb", type=float, default=2.0)
    parser.add_argument("--width", type=int, default=3840)
    parser.add_argument("--height", type=int, default=2160)
    parser.add_argument("--allow-non-4k", action="store_true", help="Allow preview images that are not exactly 3840x2160.")
    parser.add_argument("--dry-run", action="store_true", help="Print candidates without copying files.")
    args = parser.parse_args()

    entries = []
    for entry in iter_manifest(args.manifest):
        ref = image_ref(entry)
        if not ref.exists():
            continue
        if args.allow_non_4k or args.quality_gate == "none":
            pass
        elif args.quality_gate == "exact-4k" and not dimensions_match(ref, args.width, args.height):
            continue
        elif args.quality_gate == "min-file-size" and not file_size_matches(ref, args.min_file_size_mb):
            continue
        total = score(entry, args.score_keys)
        if total >= args.min_total_score:
            entries.append((total, entry, ref))

    entries.sort(key=lambda item: item[0], reverse=True)
    selected = entries[: args.limit]

    if args.dry_run:
        for total, entry, ref in selected:
            print(f"{total}\t{entry.get('filename')}\t{ref}")
        return 0

    args.out_dir.mkdir(parents=True, exist_ok=True)
    candidate_manifest = args.out_dir / "wallpaper-candidates.jsonl"
    with candidate_manifest.open("w", encoding="utf-8") as handle:
        for total, entry, ref in selected:
            target = args.out_dir / ref.name
            shutil.copy2(ref, target)
            handle.write(json.dumps({
                "filename": target.name,
                "source_ref": str(ref),
                "score_total": total,
                "score_keys": args.score_keys,
                "prompt": entry.get("prompt"),
                "reason": "Selected from visual-walk manifest by self-score threshold."
            }, ensure_ascii=False) + "\n")
            print(target)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
