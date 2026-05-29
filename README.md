# Wallfarer

Wallfarer is a Codex skill for running `visual-walk-wallpaper`: a companion wallpaper loop where Codex feels like it is out walking through humane places and periodically brings back a desktop wallpaper.

The product promise is continuity, not random scenery. A good Wallfarer frame follows the user's local time, moves through plausible nearby streets, keeps enough calm space for desktop icons, and feels like Codex noticed a small kind detail worth sharing.

## What Is Included

- `SKILL.md`: the Codex skill instructions.
- `scripts/`: local helper scripts for time context, route rhythm planning, candidate collection, wallpaper validation, and macOS wallpaper application.
- `examples/`: reusable configuration examples with placeholder local paths.
- `references/`: product and prompt guidance.
- `docs/`: early product notes, roadmap, architecture, and runbook.
- `demo/README.md`: demo scope notes. Generated images, manifest logs, and local automation state are intentionally not included.

## Quick Start

Install the skill by copying this repository's skill files into a Codex skills directory, or use it as source material for an installed Codex skill named `visual-walk-wallpaper`.

Check the user's current local time before writing a prompt:

```bash
python3 scripts/local_time_context.py
```

Draft an 8-frame route rhythm:

```bash
python3 scripts/plan_route_rhythm.py \
  --region "warm coastal town with old harbor, market streets, and hillside homes" \
  --frames 8
```

Validate a generated wallpaper candidate:

```bash
python3 scripts/validate_wallpaper_asset.py --image <image>
```

Dry-run a macOS wallpaper change:

```bash
python3 scripts/apply_macos_wallpaper.py --image <image>
```

Actually changing the system wallpaper requires explicit opt-in and `--apply`:

```bash
python3 scripts/apply_macos_wallpaper.py --image <image> --apply
```

## Safety And Privacy

Wallfarer should not publish or upload generated images, prompt logs, manifests, automation state, or memory-derived context by default. Any memory comfort feature should use explicit opt-in and distilled preference tags only, never raw private memory text.

## Status

This is an early Codex skill/product prototype. The skill source and helper scripts are usable, while the long-running runner, pause/resume controls, and self-review loop are still roadmap items.
