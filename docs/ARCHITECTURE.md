# Architecture

## Layers

1. Skill layer
   - Location: this repository's skill files, or an installed Codex skill directory.
   - Owns generation rules, quality gates, prompt style, route rhythm, and utility scripts.

2. Project tracking layer
   - Location: this repository's docs and examples.
   - Owns roadmap, decisions, demo artifacts, product docs, and future work.

3. Runtime state layer
   - Suggested local demo: `~/Pictures/wallfarer/codex-walk/`
   - Stable runtime state should live outside the git repository.

4. Automation layer
   - Prototype target: detached Codex App workspace automations.
   - Wallpaper loop: every 15 minutes, runs wallpaper generation/application in the project workspace.
   - Meditation planner: every day at 02:30, runs planning-only meditation in the project workspace.
   - Future option: macOS launchd or a local runner if image generation becomes available outside Codex App.

## Core Data Files

- `state.json`: route, current location, next plausible movement, mood policy.
- `manifest.jsonl`: every generated image and its scores.
- `wallpaper-candidates.jsonl`: approved candidate pool.
- `prompt-log.md`: readable generation and review log.
- `journals/YYYY-MM-DD.md`: daily travel note.
- `journals/YYYY-MM-DD-meditation.md`: 02:30 route planning and self-review note.

## Quality Gates

Default usable gate:

- File size >= 2MB
- Time fit matches local computer time
- Scene has human warmth
- Desktop-suitable composition

Preferred tier:

- Exact 3840x2160
- Same content quality gates as above

## Privacy Boundary

Future memory comfort must never copy raw private memory into image prompts. It should transform approved memory into coarse, local preference signals, such as "needs calmer scenes today" or "prefers warmer cafe/street imagery."
