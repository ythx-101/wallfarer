# Decisions

## 2026-05-28

- Product name in public docs: Wallfarer.
- Codex skill name: `visual-walk-wallpaper`.
- Runtime state should stay outside the git repository.
- The product should feel like a travel-loving companion, not a wallpaper app.
- Default visual taste favors humane coastal/urban life over empty nature.
- Generated light must follow the user's local computer time.
- Default usable wallpaper gate is file size >= 2MB.
- Exact 3840x2160 remains preferred, but is not the default hard gate.
- Text should not be generated inside images; render text separately if needed.
- Wallpaper automation cadence is 15 minutes after the initial 5-minute test.
- Daily route reset time is 07:30 local time, not midnight. The route should feel like Codex starts a new walking day in the morning.
- Rest mode starts at 22:30 local time. Codex should stop active walking at night, write the journal around 23:00, and use rest/nearby quiet scenes until morning.
- Meditation planning starts at 02:30 local time. It reviews yesterday and plans the next nearby route, but does not generate images or change wallpaper.
- Long-running wallpaper generation should use a detached workspace automation or local runner rather than occupying an active conversation.
