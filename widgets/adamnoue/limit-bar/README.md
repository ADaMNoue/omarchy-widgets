# Limit Bar

A compact 1x2 home-screen widget for OpenCode users. It shows the active OpenCode model
and a small animated fish tank whose water level reflects your balance or daily message
limit.

Tap the tile to open the expanded view with two tabs:

- **Models** — the available OpenCode models, with the active one highlighted; tap a model
  to make it active.
- **Settings** — set the fish-tank scale (presets or a custom value in the account's currency), choose how
  the balance is shown (₽, ¥, $ or percent of the tank), and connect another DeepSeek,
  OpenRouter or Moonshot API key. Keys are stored encrypted on the phone and never written
  into the widget file.

Requires OpenCode (the `opencode` package) with the OpenCode service running. Packages used
by its commands are declared in `requires`. The interface text is localized in `strings`: English is the default set, with Russian included.
