# Companion Travel Product Notes

Use this reference when improving the Codex Walk product, writing prompt batches, or reviewing whether the wallpaper loop still feels companionable after many frames.

## Product Review Lens

Persona: a travel-loving friend who notices small humane details and likes sharing them without demanding attention.

What already works:

- The product metaphor is strong: Codex goes out, the desktop receives the view.
- The first wallpaper can feel warm and personal because it uses shop light, wet paving, harbor hints, and life traces.
- The candidate pool and wallpaper script create a real loop instead of a pure concept.

What is immature:

- Too many prompts collapse into old lanes, wet stones, and cafe windows.
- The route has continuity, but not enough rhythm: it needs thresholds, transit, open inhabited spaces, balcony views, markets, and returns.
- The generated light can drift away from the user's actual computer time unless local time is read and included in every prompt.
- "4K" can become only a prompt adjective unless the output file is validated. The current practical gate is file size >= 2MB; exact 3840x2160 is still the preferred high-quality tier.
- Companion feel should come from selection and journals, not from placing literal messages in the image.
- The system needs anti-fatigue scoring, including `scene_variety` and `companion_feel`.

## Route Rhythm System

Think in 8-frame arcs. The geography stays plausible, but the social texture changes.

1. Arrival or establishing view: harbor, ferry edge, hotel/balcony, small plaza, station exit.
2. Warm threshold: bakery, cafe, grocery, bookshop, laundromat, florist.
3. Ordinary movement: bus stop, tram stop, bicycle stand, stair landing, ferry queue.
4. Residential texture: balconies, doorsteps, laundry, hillside homes, window plants.
5. Open-but-inhabited relief: seawall benches, harbor walk, schoolyard edge, small square.
6. Small discovery: market edge, repair shop, newspaper kiosk, boat ropes, bakery trays.
7. Elevated or looking-back beat: guesthouse balcony, slope view, terrace, upper street corner.
8. Return/rest beat: evening cafe light, harbor lamps, rain-glossy corner, quiet square.

Rules:

- Maximum 2 narrow-lane frames per 8.
- Minimum 2 open-but-inhabited frames per 8.
- Minimum 2 threshold/shop/cafe frames per 8.
- Minimum 1 transit frame per 8.
- Minimum 1 elevated or looking-back frame per 8.
- No identical scene type within the last 3 frames.

## Core Prompt Template

```text
Use case: photorealistic-natural
Asset type: 4K 16:9 desktop wallpaper for Codex Walk, a companion-style travel desktop product
Local time: <exact output of date '+%Y-%m-%d %H:%M:%S %Z %z' from the user's computer>
Time-of-day rule: <translate local time to morning / late morning / midday / afternoon / golden hour / evening / night; do not contradict it>
Route state: <region, town/neighborhood, current weather, previous continuity cue>
Scene beat: <scene_type from the route rhythm; viewpoint_scale; why this is the next plausible step>
Primary request: Create a warm, humane, lightly dreamlike travel-street scene that feels like Codex paused during its walk because it found one small detail worth sharing with the user.
Scene/backdrop: <specific local place: harbor pier, bakery threshold, bus shelter, hillside residential corner, bookshop window, seawall benches, small square, guesthouse balcony>
Human texture: Include 2-4 traces of ordinary life such as warm windows, folded chairs, bicycle, laundry, flower pots, bakery trays, harbor ropes, market crates, bus shelter light, open doorway, distant non-identifiable passersby, or shop awnings.
Continuity: Carry forward <one or two cues from the last frame: rain, paving, harbor color, awnings, slope, roof color, bus stop, cafe glow> while changing the main scene type and spatial scale.
Composition: Eye-level or chest-height walking viewpoint unless this beat is balcony/elevated; stable horizon; enough calm negative space for desktop icons; no central clutter; depth that suggests a route forward.
Mood: Pleasant, safe, companionable, lightly idealized, quietly excited to share; not lonely, not empty, not bleak.
Style: Plausible street geography with gentle Codex-like warmth; polished 4K detail; not strict documentary, not fantasy, not glossy cinematic advertising.
Avoid: empty wilderness, grand nature view without human traces, repeated narrow lane, gloomy isolation, abandoned streets, disaster mood, landmark postcard, drone view, resort ad, readable text, close faces, identifiable people, legible license plates, watermark, impossible architecture.
```

After generation, validate the actual file:

```bash
python3 scripts/validate_wallpaper_asset.py --image <candidate> --min-file-size-mb 2
```

If a specific run needs true 4K, use:

```bash
python3 scripts/validate_wallpaper_asset.py --image <candidate> --gate exact-4k --width 3840 --height 2160
```

If validation fails, do not apply the wallpaper as a product-quality frame.

## Eight-Frame Sample Route

Region: a plausible warm coastal town and nearby hillside neighborhood.

1. Harbor morning: small fishing harbor with lamps fading, cafe shutters half-open, ropes drying, benches, wet paving, pale sea at the edge.
2. Bakery threshold: street-level bakery door under an awning, warm trays inside, bicycle outside, harbor color still visible at the lane end.
3. Bus shelter turn: small bus stop by tiled walls and flower pots, timetable unreadable, distant people waiting, same damp pavement.
4. Hillside residential: gentle uphill road with balconies, laundry, window plants, old stone wall, sea glimpse between houses.
5. Small market edge: crates, folded umbrellas, shop awnings, no readable signs, warm social texture without crowding.
6. Seawall relief: open harbor walkway with benches, boats, cafe tables nearby, enough sky and water but clearly inhabited.
7. Guesthouse balcony: looking back over roofs toward the harbor, laundry lines and window lights below, same weather clearing.
8. Evening return: small square near the harbor, cafe glow, wet stone reflections, bus turning away, Codex has plausibly looped back.

## Daily Journal Voice

The journal should be small and affectionate, not dramatic. It can say where Codex went, what changed, and one quiet reason the route will continue nearby tomorrow. Do not make the user feel left behind; make the user feel remembered.
