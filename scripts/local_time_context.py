#!/usr/bin/env python3
"""Print the user's local time context for Codex Walk prompts."""

from __future__ import annotations

import argparse
import json
from datetime import datetime


def time_band(hour: int, minute: int) -> str:
    value = hour + minute / 60
    if 5 <= value < 8.5:
        return "morning opening light"
    if 8.5 <= value < 11.5:
        return "late morning street life"
    if 11.5 <= value < 14.5:
        return "midday or lunch light"
    if 14.5 <= value < 17.5:
        return "afternoon light, not sunset"
    if 17.5 <= value < 19.5:
        return "golden hour or early evening"
    if 19.5 <= value < 23.5:
        return "night walk with warm windows"
    return "late night, avoid lonely scenes unless explicitly requested"


def main() -> int:
    parser = argparse.ArgumentParser(description="Print local time and visual light guidance for Codex Walk.")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args()

    now = datetime.now().astimezone()
    record = {
        "local_time": now.strftime("%Y-%m-%d %H:%M:%S %Z %z"),
        "iso": now.isoformat(timespec="seconds"),
        "time_band": time_band(now.hour, now.minute),
    }
    if args.format == "json":
        print(json.dumps(record, ensure_ascii=False))
    else:
        print(f"local_time={record['local_time']}")
        print(f"time_band={record['time_band']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
