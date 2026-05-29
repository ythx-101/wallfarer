# Backlog

## Product

- Define first-run setup flow.
- Define pause/resume behavior.
- Define how user changes route preference.
- Decide whether default cadence is 15 minutes or user-selected.
- Decide how visible daily journal should be.

## Engineering

- Build a stable runner that reads config, generates/refills candidates, validates files, and applies wallpaper.
- Add structured route state updates.
- Add candidate de-duplication.
- Add failure fallback to previous good wallpaper.
- Add file cleanup policy.
- Add 2MB quality gate to manifest scoring.

## Memory Comfort

- Identify whether Codex memory is accessible in Codex App.
- Design opt-in memory adapter.
- Distill memory into mood/preference tags.
- Add privacy tests: no raw private text in prompt logs.

## Self-Improve

- Build a review command for last N manifest entries.
- Add scene repetition report.
- Add time-fit report.
- Add quality gate report.
- Add prompt policy proposal format.

## Text Display

- Decide text surface: journal, dashboard, overlay, or sidecar card.
- Design text tone.
- Avoid generated image text.
- Prototype deterministic local text rendering.
