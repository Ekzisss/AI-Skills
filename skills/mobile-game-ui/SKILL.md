---
name: mobile-game-ui
description: Use when designing, building, or polishing mobile game UI, HUDs, lobbies, shops, modals, upgrade cards, or responsive touch layouts for portrait or landscape mobile games in Godot, Unity, or web/native engines
---

# Mobile Game UI

## Overview

Design mobile game interfaces grounded in **real, uncropped in-game UI screenshots** (menus, lobbies, shops, HUDs, upgrade/deck screens, modals, settings) and synthesized patterns from 120+ popular mobile games — avoiding flat "programmer UI", cramped touch targets, and desktop-style clutter.

**Core principle:** Always inspect matching real-game screenshots of the exact screen type you are building (`menu`, `shop`, `hud`, `upgrade`, `modal`, `settings`) before laying it out.

## When to Use

- Building or redesigning a mobile game main menu, lobby, HUD, shop, upgrade modal, results screen, settings screen, or bottom nav bar
- Fixing mobile UI that feels flat, cluttered, hard to tap, or clipped by notches/gesture bars
- Choosing portrait vs. landscape control ergonomics, color hierarchy, typography, or button polish

**When NOT to use:** Desktop-only SaaS/web apps (use `frontend-design`) or low-level Unity UXML/uGUI API syntax alone (combine with `ui-uitk` / `ui-ugui`).

## Workflow (Follow in Order)

1. **Pull 2–4 matching real UI captures** for the exact screen type & orientation:
   ```bash
   python3 ~/.agents/skills/mobile-game-ui/scripts/find_refs.py --screen <menu|shop|hud|upgrade|modal|settings> --orientation <portrait|landscape> --limit 4
   ```
   Optional filters: `--genre <genre>`, `--tone <dark|balanced|light>`, `--search <keyword>`, `--list-screens`, `--list-genres`.
2. **Visually inspect 2–3 screenshots** using `read_file` on the exact paths printed by `find_refs.py`. Study:
   - What sits in the top bar vs. bottom thumb zone
   - How much center breathing room stays open
   - Panel framing, 3D button depth, icon density, and text contrast
3. **Consult [patterns.md](references/patterns.md)** for exact screen blueprints, safe-area insets, rarity colors, animation timings, and Godot 4 / Unity implementation recipes.
4. **Lock ergonomics before styling:**
   - Wrap all HUD/menus in a Safe Area container (top `48–60dp`, bottom `34dp` portrait; sides `44–56dp` landscape).
   - Place primary CTAs (`PLAY`, `BATTLE`, `UPGRADE`, nav tabs) in the bottom 35% thumb zone; tuck `Pause`/`Settings`/`Close` in the top corners.
   - Enforce `>= 48×48dp` (`~132px` @1080p) touch targets and `>= 12dp` gaps.
5. **Apply game-grade visual craft:**
   - **60-30-10 color rule:** calm low-saturation background (60%), elevated framed panels (30%), high-saturation accents reserved strictly for CTAs & rewards (10%).
   - **Tactile depth:** 3D bottom lip (`4–8px` darker bottom border) + subtle top highlight; collapse bottom lip & scale to `0.94` on press.
   - **Legibility:** Icon + number instead of word + number; outline (`2–4px`) + drop shadow or dark translucent pill behind every HUD counter.
   - **4 button states:** Default, Pressed, Disabled (greyed + red cost if unaffordable), Ready/Highlight (subtle pulse or red-dot badge).
6. **Add micro-interaction juice:**
   - Tap squash/spring (`0.06s` down -> `0.14s` back-out), modal dim (`rgba(0,0,0,0.7)`) + pop (`0.22s`), counter roll-ups, and reward fly-to-HUD.

## Quick Reference

| Need | Resource |
|---|---|
| Find real UI screenshots by screen type | `python3 ~/.agents/skills/mobile-game-ui/scripts/find_refs.py --screen menu --orientation portrait` |
| List available screen types & counts | `python3 ~/.agents/skills/mobile-game-ui/scripts/find_refs.py --list-screens` |
| Browse full game catalog | [references/catalog.md](references/catalog.md) |
| Full structured JSON DB | [references/games_100.json](references/games_100.json) |
| Blueprints, specs & engine recipes | [references/patterns.md](references/patterns.md) |
| Local real UI captures (198 images) | `references/screenshots/<slug>/<type>__<label>.jpg` |

## Common Mistakes

| Mistake | Fix |
|---|---|
| Flat solid rectangles with default engine buttons | Add 3D bottom lip, consistent corner radius, subtle border + shadow, and pressed-state collapse |
| Primary CTA or nav bar placed at the top | Move primary actions to bottom 35% thumb zone; keep top for read-only counters & Pause |
| Text labels (`Coins: 500`, `HP: 100`) | Replace with `[Icon] 500` and color-coded bars/pips |
| Unoutlined text floating over busy gameplay | Add `2–4px` dark outline + shadow, or place inside a `65%` dark translucent pill |
| Tiny desktop font sizes (`12–16px` @1080p) | Minimum `28px` body, `36–52px` buttons, `40–72px` HUD counters at 1080p reference |
| Modals blinking open with no backdrop | Dim background `65–75%` black and animate panel `scale 0.8 -> 1.0` (`TRANS_BACK`) |
