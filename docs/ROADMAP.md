# Roadmap

## v0.1 Private Alpha

Status: in progress.

- Codex skill installed and discoverable.
- Single image generation works as preview.
- Wallpaper application works.
- Local time rule added.
- File size quality gate added.
- Scene rhythm added to avoid alley fatigue.

## v0.2 Usable Daily Loop

- 15-minute wallpaper rotation.
- Candidate pool refill.
- 02:30 meditation planning phase.
- Daily route reset after 07:30 local time.
- Night rest mode after 22:30 local time.
- 23:00 daily journal.
- Failure fallback if generation fails.
- Pause/resume control.
- Route state persists across sessions.

## v0.3 Memory Comfort

Goal: scenes gently adapt to the user's emotional context without becoming invasive.

Requirements:

- Explicit opt-in before reading any memory source.
- Only use distilled preference signals, never raw memory text in prompts.
- Add mood controls such as calmer, brighter, more social, quieter, more cafe-like, more harbor-like.
- Add safety rule: avoid making the user feel diagnosed or watched.

Possible output:

- A scene bias like "warm afternoon cafe exterior with people nearby but not identifiable."
- A small journal note like "I kept the walk near shop windows today."

## v0.4 Self-Improve

Goal: the product notices its own fatigue and quality drift.

Requirements:

- Review last N wallpapers.
- Detect repeated scene types, wrong time-of-day, low human warmth, low file size, and overuse of alleys.
- Propose prompt/rule changes.
- Keep a changelog of prompt policy updates.
- Never silently rewrite the skill without recording the decision.

## v0.5 Text Display

Goal: add short travel notes without relying on generated image text.

Options:

- A small local HTML dashboard.
- A desktop widget-like overlay.
- A daily journal notification.
- A rendered sidecar image/card with real text drawn locally after generation.

Rule:

- Generated images should still avoid readable text. If text is needed, render it locally with deterministic typography.

## Later

- Stable Codex App project automation.
- Route library by region.
- User controls for 15/30 minutes, mood, route type, and pause.
- Multi-day continuity.
