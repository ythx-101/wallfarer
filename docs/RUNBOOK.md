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

## Apply Wallpaper

```bash
python3 scripts/apply_macos_wallpaper.py \
  --image <image> \
  --apply
```
