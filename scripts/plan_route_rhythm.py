#!/usr/bin/env python3
"""Draft an anti-fatigue Codex Walk route rhythm."""

from __future__ import annotations

import argparse
import json
import random


BEATS = [
    {
        "scene_type": "harbor_morning",
        "viewpoint_scale": "open-inhabited",
        "route_movement": "start near the harbor edge while cafe shutters open nearby",
        "human_texture": ["harbor ropes", "benches", "half-open cafe shutters", "distant non-identifiable workers"],
    },
    {
        "scene_type": "bakery_threshold",
        "viewpoint_scale": "close-threshold",
        "route_movement": "turn from the harbor street toward a warm bakery doorway",
        "human_texture": ["bakery trays", "bicycle by the wall", "striped awning", "warm window light"],
    },
    {
        "scene_type": "bus_or_tram_stop",
        "viewpoint_scale": "transit-edge",
        "route_movement": "walk uphill to a small stop that keeps the route plausible",
        "human_texture": ["bus shelter light", "flower pots", "unreadable timetable", "two distant waiting figures"],
    },
    {
        "scene_type": "hillside_residential",
        "viewpoint_scale": "medium-street",
        "route_movement": "continue into a lived-in hillside residential corner",
        "human_texture": ["laundry balconies", "window plants", "tiled doorsteps", "sea glimpse between houses"],
    },
    {
        "scene_type": "market_edge",
        "viewpoint_scale": "close-threshold",
        "route_movement": "descend toward a small market edge instead of another lane",
        "human_texture": ["produce crates", "folded umbrellas", "shop awnings", "warm interior shelves"],
    },
    {
        "scene_type": "seawall_with_benches",
        "viewpoint_scale": "open-inhabited",
        "route_movement": "open out to the seawall for visual relief while staying near people",
        "human_texture": ["benches", "boats", "cafe tables nearby", "harbor lamps"],
    },
    {
        "scene_type": "guesthouse_balcony",
        "viewpoint_scale": "elevated-lookback",
        "route_movement": "pause above the street and look back over the route",
        "human_texture": ["laundry lines below", "warm windows", "roof edges", "harbor glow"],
    },
    {
        "scene_type": "evening_return",
        "viewpoint_scale": "small-square",
        "route_movement": "loop gently back toward a small square near the harbor",
        "human_texture": ["cafe glow", "wet stone reflections", "bus turning away", "folded chairs"],
    },
]


def planned_beats(frame_count: int, seed: str | None) -> list[dict]:
    beats = BEATS.copy()
    if seed:
        rng = random.Random(seed)
        middle = beats[1:-1]
        rng.shuffle(middle)
        beats = [beats[0], *middle, beats[-1]]

    plan = []
    for index in range(frame_count):
        beat = beats[index % len(beats)].copy()
        beat["frame"] = index + 1
        plan.append(beat)
    return plan


def print_markdown(region: str, plan: list[dict]) -> None:
    print(f"# Codex Walk Route Rhythm: {region}")
    print()
    for item in plan:
        details = ", ".join(item["human_texture"])
        print(f"{item['frame']}. {item['scene_type']} ({item['viewpoint_scale']}): {item['route_movement']}. Human texture: {details}.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Draft an anti-fatigue 8-frame Codex Walk route rhythm.")
    parser.add_argument("--region", default="warm coastal town and nearby hillside neighborhood")
    parser.add_argument("--frames", type=int, default=8)
    parser.add_argument("--seed", help="Optional seed to shuffle the middle beats while keeping arrival and return.")
    parser.add_argument("--format", choices=("markdown", "jsonl"), default="markdown")
    args = parser.parse_args()

    plan = planned_beats(args.frames, args.seed)
    if args.format == "jsonl":
        for item in plan:
            record = {"region": args.region, **item}
            print(json.dumps(record, ensure_ascii=False))
    else:
        print_markdown(args.region, plan)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
