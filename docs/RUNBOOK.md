# Runbook

## Check Local Time

```bash
python3 scripts/local_time_context.py
```

## Plan Route Rhythm

```bash
python3 scripts/plan_route_rhythm.py \
  --region "warm coastal town with old harbor, market streets, and hillside homes" \
  --frames 8
```

## Validate Wallpaper

Default 2MB gate:

```bash
python3 scripts/validate_wallpaper_asset.py \
  --image <image>
```

Strict 4K gate:

```bash
python3 scripts/validate_wallpaper_asset.py \
  --gate exact-4k \
  --image <image>
```

## Collect Candidates

Dry-run first (prints selected candidates, copies nothing):

```bash
python3 scripts/collect_wallpaper_candidates.py \
  --manifest <manifest.jsonl> \
  --out-dir <wallpaper-candidates-dir> \
  --dry-run
```

## Apply Wallpaper

Dry-run (default, does not change the wallpaper):

```bash
python3 scripts/apply_macos_wallpaper.py \
  --image <image>
```

Apply, only after the user explicitly enables wallpaper changes:

```bash
python3 scripts/apply_macos_wallpaper.py \
  --image <image> \
  --apply
```
