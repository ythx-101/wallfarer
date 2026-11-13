# Wallfarer

Wallfarer is a Codex skill (`visual-walk-wallpaper`) for Codex users on macOS who want a calm, companion-like desktop: instead of random wallpapers, Codex "walks" through humane street scenes that follow your computer's local time and a plausible route, produces 4K wallpaper candidates, and rotates them on a schedule.

**中文简介：** Wallfarer 是一个 Codex Skill：让 Codex 像出门散步一样，按你电脑的本地时间生成连续的 4K 街景 AI 壁纸，在 macOS 上定时轮换，并写每日旅行日记。适合想要桌面陪伴感、而不是随机风景图的人。

## What It Is

The product promise is continuity, not random scenery. A good Wallfarer frame follows the user's local time, moves through plausible nearby streets, keeps enough calm space for desktop icons, and feels like Codex noticed a small kind detail worth sharing.

## How It Works

1. Read your computer's local time (`scripts/local_time_context.py`) so the light in the scene matches the clock.
2. Plan an 8-frame route rhythm (`scripts/plan_route_rhythm.py`) so consecutive scenes stay on one believable walk.
3. Codex generates the candidate images.
4. The scripts check file quality and collect approved frames into a candidate pool (`scripts/validate_wallpaper_asset.py`, `scripts/collect_wallpaper_candidates.py`).
5. On a schedule, a chosen candidate is set as the macOS wallpaper (`scripts/apply_macos_wallpaper.py`), and a small daily travel journal is written.

**The images are produced by Codex's own image-generation ability. The scripts in this repository do not generate images.** They handle time context, route planning, file validation, candidate collection, and wallpaper application.

## Requirements

- macOS for validating images, collecting candidates, and setting the wallpaper (these use `sips` and `osascript`). `local_time_context.py` and `plan_route_rhythm.py` work on any platform.
- Python 3.9+. Scripts use only the standard library, so there is nothing to `pip install`.
- A Codex environment that can generate images.

## Install

Clone this repository into your Codex skills directory under the skill name `visual-walk-wallpaper`:

```bash
git clone https://github.com/ythx-101/wallfarer.git <your-codex-skills-dir>/visual-walk-wallpaper
```

See the [Codex skills documentation](https://developers.openai.com/codex/skills) for where your Codex skills directory is.

## Quick Start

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

Validate a generated wallpaper candidate (macOS):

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

Run the tests (standard library only, no macOS needed):

```bash
python3 -m unittest discover -s tests
```

## Scripts

| Script | What it does | Needs macOS |
| --- | --- | --- |
| `scripts/local_time_context.py` | Prints local time and a matching light/time band. | No |
| `scripts/plan_route_rhythm.py` | Drafts an anti-fatigue route rhythm of scene beats. | No |
| `scripts/validate_wallpaper_asset.py` | Checks file size and/or exact pixel dimensions. | Yes (`sips`) |
| `scripts/collect_wallpaper_candidates.py` | Copies well-scored frames into a candidate folder and manifest. Never changes the wallpaper. | Yes (`sips`, for the 4K gate) |
| `scripts/apply_macos_wallpaper.py` | Dry-runs or applies a wallpaper. | Yes (`sips`, `osascript`) |

## Configuration Examples

`examples/codex-walk.yaml` and `examples/madeira.yaml` are reference configurations for Codex and for people. No script reads these files automatically; they show the settings (interval, journal time, geography lock, image parameters) that `SKILL.md` expects Codex to work with.

## When To Use / Not Use

Use Wallfarer if you are a Codex user who wants a coherent, human, companion-like desktop that changes slowly through the day.

It is probably not for you if you want a huge image library, purely natural landscapes, wallpaper setting on Windows or Linux, or an out-of-the-box background service (the long-running runner is not built yet).

Compared with a typical random wallpaper rotator, Wallfarer aims for a connected route, scenes that fit your local time, a file-quality gate before anything becomes a candidate, and a short daily journal.

## FAQ

**Does Wallfarer generate images by itself? (它自己会出图吗？)**
No. Codex generates the images. The scripts handle time, route, validation, and rotation.

**Does it work on Windows or Linux? (支持 Windows / Linux 吗？)**
Setting the wallpaper is macOS-only. The time and route scripts run anywhere; the other scripts depend on `sips`.

**Will it change my wallpaper without asking? (会擅自改壁纸吗？)**
No. `apply_macos_wallpaper.py` is a dry run by default and needs an explicit `--apply`. The user must also enable `apply_system_wallpaper` first.

**How often does the wallpaper change? (多久换一次？)**
The design supports 15 or 30 minutes, with 15 as the default. The long-running runner is still on the roadmap.

**Why do the scenes follow my local time? (为什么按本地时间？)**
`local_time_context.py` reads your computer's time, and the skill scores each image on `time_fit` against it.

**What counts as a "4K" wallpaper here? (怎样算 4K？)**
By default, a file of at least 2MB. `--gate exact-4k` requires exactly 3840x2160.

**Does it upload images or read my memory? (会上传图片或读取记忆吗？)**
Not by default. A memory comfort feature is a roadmap item; it would be opt-in and use distilled preference tags only.

**Can I pick a different region? (能换地区吗？)**
Yes: `plan_route_rhythm.py --region "<place>"`, and see the `geography_lock` section of `examples/madeira.yaml`.

## Safety And Privacy

Wallfarer should not publish or upload generated images, prompt logs, manifests, automation state, or memory-derived context by default. Any memory comfort feature should use explicit opt-in and distilled preference tags only, never raw private memory text.

## Status

This is an early Codex skill/product prototype. The skill source and helper scripts are usable, while the long-running runner, pause/resume controls, and self-review loop are still roadmap items.

## Project Docs

- [`SKILL.md`](SKILL.md): the Codex skill instructions.
- [`docs/RUNBOOK.md`](docs/RUNBOOK.md): command runbook.
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md): architecture notes.
- [`docs/ROADMAP.md`](docs/ROADMAP.md): roadmap.
- [`docs/PRODUCT_BRIEF.md`](docs/PRODUCT_BRIEF.md), [`docs/DECISIONS.md`](docs/DECISIONS.md), [`docs/BACKLOG.md`](docs/BACKLOG.md): product notes.
- [`references/companion-travel-product.md`](references/companion-travel-product.md): product and prompt guidance.
- [`demo/README.md`](demo/README.md): demo scope notes. Generated images, manifest logs, and local automation state are intentionally not included.
