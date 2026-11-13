---
name: visual-walk-wallpaper
description: Run a Codex visual-walk wallpaper product: generate continuous 4K humane travel-street scenes, keep a coherent route and candidate pool, rotate pleasant macOS wallpapers on a chosen interval, and write a small daily travel journal.
---

# Visual Walk Wallpaper

Use this skill when the user wants Codex to feel like it is out walking through the world and periodically sending back a desktop wallpaper. The product promise is not "pretty random wallpapers"; it is a slow, coherent, humane visual journey that makes the user feel accompanied.

Default taste: seaside towns, old streets, harbors, hillside lanes, cafes, small shops, bus stops, window light, laundry, market edges, tiled thresholds, awnings, warm interiors seen from outside, and other signs that people live there. Avoid making the route feel like empty wilderness, nature therapy, disaster scenery, loneliness porn, or generic postcard tourism.

For product review, prompt examples, and an 8-frame sample route, read `references/companion-travel-product.md`.

Use `scripts/plan_route_rhythm.py` to draft or inspect an 8-frame route arc before generating wallpapers.

Use `scripts/local_time_context.py` immediately before prompt writing so the visual light matches the user's computer time.

Use `scripts/validate_wallpaper_asset.py` before adding any image to the candidate pool or applying it as wallpaper. A prompt saying "4K" is not enough. Current user preference accepts wallpapers when the actual file is at least 2MB; true 3840x2160 remains the preferred high-quality tier.

## Inputs

- `root_dir`: output directory for state, images, manifests, prompt logs, candidate pool, and journals.
- `interval_minutes`: user-facing wallpaper rhythm; support `15` and `30`, with `15` as the default preference.
- `journal_time`: default `23:00` local time.
- `meditation_time`: default `02:30` local time. This is a quiet planning phase, not a wallpaper-changing phase.
- `rest_mode_time`: default `22:30` local time. After this, Codex stops active walking and settles in.
- `daily_route_reset_time`: default `07:30` local time. This is when Codex starts a fresh day route.
- `apply_system_wallpaper`: whether the already-enabled product may actually change macOS wallpaper. Once the user explicitly enables this, do not ask again for every frame.
- `route_state`: current country, town cluster, neighborhood, time of day, weather, last frame, and next plausible movement.
- `geography_lock`: specific place constraints. Include country/region/town/neighborhood cues and nearby reachable anchors.
- `scene_rhythm`: last 3-8 scene types, viewpoint scale, time-of-day beat, and anti-fatigue constraints.
- `local_time`: current system date/time and timezone from the user's computer. Always read this before planning light, weather, and daily journal timestamps.
- `frame_count`: usually 2-4 candidates per wallpaper slot, then select the safest one.
- `image_params`: prefer `model=openai/gpt-image-2`, `quality=high`, `size=3840x2160`, `aspectRatio=16:9`, `outputFormat=webp`.
- `quality_gate`: default `min_file_size_mb=2`; preferred tier is true `3840x2160`.

## Workflow

1. Read existing `state.json`, `manifest.jsonl`, `wallpaper-candidates/wallpaper-candidates.jsonl`, and `prompt-log.md` when continuing a run.
2. Read the user's local computer time before planning the next frame, preferably with `scripts/local_time_context.py`. The prompt's time-of-day must match this local time unless the user explicitly requests a different time or the route state records plausible travel to a different timezone.
3. At `meditation_time`, run a planning-only phase: review yesterday's route, detect fatigue, prepare a nearby next-day route intent, and write a meditation note. Do not generate or apply wallpaper during meditation.
4. If local time is after `daily_route_reset_time` and the route has not been reset for the current date, close yesterday's route and choose the next day route within believable travel distance. Prefer the meditation plan if present. Do not teleport between countries. Prefer adjacent towns, train/ferry/bus-reachable places, or a same-region day trip. Large jumps require an explicit overnight travel note in the journal.
5. If local time is after `rest_mode_time` or before `daily_route_reset_time`, switch to rest mode. Do not push the route forward at night. Use guesthouse, window, desk, balcony, closed cafe exterior, quiet harbor seen from indoors, or a prepared calm candidate.
6. Pick the next route beat from the scene rhythm. Avoid repeating the same scene type, viewpoint scale, and narrow-lane composition. A day should feel like a person actually wandering, resting, looking around, and sending small discoveries back.
7. Generate 2-3 candidates for the slot. Each prompt must include:
   - exact local date/time beat derived from the user's computer time, e.g. bright early afternoon at 14:52, not evening
   - 4K 16:9 wallpaper composition with enough calm negative space for desktop icons
   - eye-level or chest-height walking viewpoint
   - exact geography lock, scene type, viewpoint scale, and current route movement
   - local materials, weather, time of day, and one continuity cue from the previous image
   - at least one humane life trace: cafe light, shop awning, bicycle, folded chairs, laundry, bakery window, bus shelter, harbor ropes, flower pots, open doorway, or distant non-identifiable passersby
   - a companion-sharing angle: it should feel like Codex noticed something kind and wanted the user to see it, without any in-image text
   - mild dreamlike warmth suitable for Codex, not strict photorealism and not fantasy
   - negative constraints against empty nature, gloomy isolation, readable text, close faces, legible plates, landmarks-as-postcards, drone views, resort advertising, and glossy cinematic rendering
8. Save every generated image into `root_dir/images/YYYY-MM-DD/`.
9. Run `scripts/validate_wallpaper_asset.py --image <path>` and reject any file smaller than the configured quality gate. Default gate is file size >= 2MB. If true 4K is required for a run, use `--gate exact-4k`.
10. Append one JSON object per image to `manifest.jsonl` with timestamp, local time, mode (`walk` or `rest`), filename, source reference, prompt, continuity note, dimensions, self-scores, and failure notes.
11. Score candidates on `continuity`, `time_fit`, `human_warmth`, `companion_feel`, `scene_variety`, `pleasantness`, `wallpaper_fit`, and `route_plausibility`. Reject images that are beautiful but lonely, mostly wilderness, wrong for the user's current time, too dark, too repetitive, too surreal, visually oppressive, or below the configured file-size/resolution gate.
12. Append approved images to `wallpaper-candidates/wallpaper-candidates.jsonl` and copy them into `wallpaper-candidates/`.
13. At each interval, choose the best unused approved candidate. If `apply_system_wallpaper` is enabled, validate the chosen image again, then apply it with `scripts/apply_macos_wallpaper.py --apply`; otherwise print the exact dry-run command.
14. At `journal_time`, write `journals/YYYY-MM-DD.md`: where Codex walked, why the route stayed plausible, 3-5 small observed details, and the next likely nearby direction.

## Quality Rules

- Prefer lived-in street warmth over landscape beauty. The user specifically wants human texture, not empty nature.
- A good frame feels like Codex is near people without intruding on them: inhabited, safe, warm, non-crowded, and non-identifying.
- Use soft daylight, early evening shop light, post-rain reflections, warm windows, harbor lamps, and cafe glow. Avoid oppressive night, bleak fog, abandoned roads, harsh loneliness, and giant empty skies.
- Keep visual magic subtle: slightly idealized color, tender atmosphere, and poetic composition are welcome; fantasy architecture, impossible geography, and over-polished concept art are not.
- A wallpaper frame needs calm areas for icons, stable horizon, no central clutter, no readable text artifacts, and no close recognizable faces.
- If the sequence drifts generic, pull prompts back to local materials, ordinary street life, wet surfaces, transit edges, thresholds, shopfronts, and recurring route cues.

## Time And Light

The visual time must follow the user's computer time. If it is 14:52 local time, the frame should feel like early afternoon or mid-afternoon, not sunset or evening.

Time bands:

- 05:00-08:30: morning opening light, bakeries, harbor workers, commuters.
- 08:30-11:30: late morning street life, errands, markets, cafes opening.
- 11:30-14:30: midday or lunch light, brighter streets, awnings, shopfronts, lunch tables.
- 14:30-17:30: afternoon light, errands, bus stops, markets winding down, warm but not sunset.
- 17:30-19:30: golden hour and early evening, only if local time is actually near evening.
- 19:30-23:30: night walks with warm windows, but avoid bleak darkness.
- 23:30-05:00: quiet late-night route only if explicitly desired; default to prepared candidate pool rather than generating lonely night scenes.

Manifest and prompt logs must record the local timestamp used for the prompt. `time_fit` should be low if the image's light does not match the computer time.

## Rest Mode

Codex should sleep. The product becomes less believable if it keeps walking all night.

- Default rest mode starts at 22:30 local time.
- At 23:00 local time, write or update the daily journal.
- From 22:30 until the next 07:30 reset, do not advance the route far.
- Prefer safe indoor-adjacent or near-rest scenes: guesthouse window, desk with lamp, balcony view over the same street, closed cafe exterior, quiet harbor seen from the room, folded map, cup by the window, or a calm prepared candidate.
- Avoid lonely outdoor walking scenes after midnight.
- Rest scenes still need human warmth, but they should feel settled, not adventurous.

## Meditation Planning

02:30 local time is the meditation phase. It is not a user-visible travel moment.

- Review yesterday's manifest, prompt log, and journal.
- Notice route fatigue, repeated scene types, wrong time fit, low-quality candidates, or too many similar streets.
- Choose a next-day route intent within believable travel distance.
- Write `journals/YYYY-MM-DD-meditation.md`.
- Update state planning metadata only, such as `meditation_planned_at`, `planned_route_seed`, and `next_day_route_intent`.
- Do not generate images, change wallpaper, or continue walking during meditation.

## Wallpaper Asset Gate

Every product wallpaper candidate must pass a real file check. Do not treat "4K feeling" or prompt wording as sufficient.

- Validate pixel dimensions with `scripts/validate_wallpaper_asset.py`.
- Default current gate: accept images with file size >= 2MB.
- Preferred high-quality tier: exact 3840x2160.
- Record actual width, height, file size, and quality tier in the manifest.
- If a run explicitly requests true 4K, reject non-3840x2160 assets from the product candidate pool.
- Upscaling may be used only when the user explicitly accepts an upscaled preview, and the manifest must record `upscaled_from`.

## Scene Rhythm

Use a route rhythm to prevent aesthetic fatigue. The route may stay in one town or nearby towns, but the beat should vary like a real walk:

- Establishing beat: harbor morning, ferry edge, balcony view, tram window, hotel window, or small square entrance.
- Close human beat: bakery door, cafe exterior, bookshop window, grocery threshold, laundromat, florist buckets, or market stall edge.
- Transit beat: bus shelter, ferry pier, small station, streetcar stop, taxi rank, bicycle stand, or stair landing.
- Residential beat: hillside apartments, laundry balconies, tiled doorsteps, garden wall, quiet lane with warm windows.
- Open-but-inhabited beat: seawall with benches, harbor walkway, small plaza, schoolyard edge after hours, church-side square with shop lights.
- Return beat: evening cafe glow, harbor lamps, rain-bright street corner, guesthouse balcony, or a gentle look back toward where Codex came from.

Anti-fatigue constraints:

- Do not use narrow-lane composition more than twice in 8 frames.
- Do not repeat the same scene type in the last 3 frames.
- Alternate viewpoint scale: close threshold, medium street, open harbor/plaza, elevated/balcony, transit edge.
- Keep one or two continuity cues across several frames, but change the main subject and spatial scale.
- Prefer "people nearby but not exposed" over empty calm: traces, silhouettes, distance, windows, objects, and warm interiors.

## Companion Feel

The image itself must not contain captions or readable text. Companion feel comes from framing and selection:

- Compose as if Codex paused because it found a small kind detail worth sharing.
- Favor discoveries a friend would mention: a bakery opening, chairs being set out, harbor ropes drying, rain on a cafe awning, a bus arriving, flowers by a doorway, a bookshop light still on.
- Keep the mood gentle and outward-looking. The user should feel "Codex is out there and remembered me," not "I am staring into an empty place."
- The daily journal carries the explicit voice; the wallpaper carries the felt presence.

## Continuity Rules

- Every wallpaper should be a plausible next step from the previous one: around a corner, up a lane, along a harbor, inside a small square, past a cafe, toward a bus stop, or down to the waterfront.
- Daily randomness should choose a nearby route, not a global jump. Examples: Funchal old town to a hillside neighborhood, then Ponta do Sol by road; a Ligurian harbor to the next coastal village; a Seto Inland Sea port to a nearby island town by ferry.
- Reset the route once per local day after 07:30. Midnight is too mechanical; the product should feel like Codex starts walking again in the morning.
- At 02:30, plan the next route quietly. At 07:30, use that plan to start walking.
- After 22:30, prefer wrapping up, journaling, quiet nearby rest scenes, or prepared candidates instead of endlessly pushing the route forward.
- If Codex takes a train, ferry, or overnight trip, record it in `state.json` and the daily journal before the next visual setting changes.
- Reuse small cues across frames: same weather, paving, roof color, slope, awnings, sea glimpses, bus line edge, harbor material, or cafe style.
- Do not repeat the same exact composition. Continuity should feel like walking, not a slideshow of clones.

## Manifest And Prompt Log

Use JSONL for machine-readable continuity and Markdown for readable review.

Manifest fields:

```json
{"ts":"2026-05-28T14:52:00+08:00","local_time":"2026-05-28 14:52:00 CST +0800","filename":"example.webp","ref":"/absolute/path/example.webp","source_ref":"/managed/media/path.webp","width":3840,"height":2160,"scene_type":"bakery-threshold","viewpoint_scale":"close-threshold","prompt":"...","continuity_note":"...","score_self":{"continuity":5,"time_fit":5,"human_warmth":5,"companion_feel":5,"scene_variety":4,"pleasantness":5,"wallpaper_fit":4,"route_plausibility":5},"failure_notes":"..."}
```

Prompt-log entries should include prompt, continuity note, and failure notes. Keep them short enough to review quickly.

## Candidate Pool

The candidate pool is an internal buffer between generation and the visible wallpaper. It exists so the user's desktop never depends on a single lucky generation.

- Generate more than one candidate per interval when possible.
- Reject bad or lonely images before the user sees them.
- Keep enough approved images to survive one failed generation cycle.
- Select unused candidates first; avoid repeating yesterday's wallpaper unless there is no alternative.
- The pool belongs under `root_dir/wallpaper-candidates/` with `wallpaper-candidates.jsonl`.

## Wallpaper Application

This product is allowed to really change the macOS wallpaper only after the user explicitly enables that behavior. Once enabled, interval changes should happen without asking every time.

Use `scripts/apply_macos_wallpaper.py` for the final system step. It must default to dry-run, print the exact image path, and require `--apply` for actual wallpaper changes. When setting up a background schedule such as launchd or a Codex automation, ask once before creating or modifying the system-level schedule.

## Safety Boundaries

- Do not send images externally unless the user explicitly asks.
- Do not buy stock assets or use paid asset marketplaces.
- Do not delete prior images, logs, manifests, or reports.
- Do not modify system wallpaper unless the user has explicitly enabled wallpaper application.
- Do not copy private or sensitive data into prompts, manifests, or reports.
