# Mobile Game UI Patterns — Synthesized from 100 Top Mobile Games

Concrete layout blueprints, visual proportions, color rules, typography specs, and polish patterns distilled from 100 popular mobile games (43 portrait, 57 landscape).

---

## 1. Ergonomics, Safe Areas & Touch Targets

### Safe Area Insets (Mandatory)
Never anchor HUD or interactive controls to raw screen edges.
- **Portrait (9:16 to 9:21):** Top safe margin `48–60dp` (notch / Dynamic Island), Bottom safe margin `34dp` (iOS home indicator / Android gesture bar), Side margin `16dp`.
- **Landscape:** Left/Right safe margin `44–56dp` (camera cutout), Bottom safe margin `21dp`, Top margin `12–16dp`.
- **Aspect ratio scaling:** Design around a reference canvas (`1080×1920` portrait or `1920×1080` landscape) using anchor-based stretch/expand (`canvas_items` + `expand` in Godot; `Scale With Screen Size` Match 0.5 in Unity) so ultra-wide phones (`20:9`) expand background/playfield without clipping HUD.

### Thumb Zones
- **Bottom 35% (Natural Zone):** Primary CTAs (`PLAY`, `ROLL`, `END TURN`, `UPGRADE`), virtual joystick (bottom-left), ability arc (bottom-right), 4–5 tab bottom navigation bar.
- **Middle 40% (Focus / Playfield Zone):** Keep unobstructed during gameplay. In menus/lobbies, use this for the hero character, live stage preview, or scrollable card grid.
- **Top 25% (Glance & Danger Zone):** Read-only counters (HP, score, wave, currencies, timer) and low-frequency/destructive buttons (`Pause`, `Settings`, `Quit`, `Close X`).

### Touch Targets & Spacing
- Minimum interactive target: **`48×48dp`** (`~132×132px` at 1080p).
- Primary action CTA height: **`64–84dp`** (`~180–230px` at 1080p); width `45–75%` of portrait screen.
- Minimum gap between adjacent tappable buttons: **`12dp`** (`~32px` at 1080p).
- For fast-paced gameplay buttons, make the invisible hitbox `15–25%` larger than the visible sprite.

---

## 2. Eight Proven Screen Blueprints

### A. Hyper/Hybrid-Casual Arcade HUD (Portrait)
*Refs: `knife-hit`, `archero`, `survivor-io`, `helix-jump`, `block-blast`*
```
+----------------------------------+
| [Pause]   [● ● ○ ○ ⚔]    [💎346] |  <- Top safe strip (<= 10% height)
|             STAGE 1              |
|                                  |
|         UNOBSTRUCTED             |  <- Core playfield (75-80% height)
|          PLAYFIELD               |
|                                  |
| [Ammo/Knife stack]               |  <- Peripheral edge indicator
+----------------------------------+
```
- Maximum 3–4 HUD clusters on screen.
- Use silhouette/pip stacks (like `knife-hit` knives or `clash-royale` elixir pips) instead of text labels whenever possible.

### B. Portrait Lobby / Meta Hub (5-Tab Standard)
*Refs: `archero`, `survivor-io`, `royal-match`, `afk-arena`, `clash-royale`, `mob-control`*
```
+----------------------------------+
| [Avatar/Lv] [⚡20/20] [🪙12K] [💎+] |  <- Multi-currency funnel header
| [Event]                  [Quest] |  <- Peripheral timed LiveOps (max 2-3/side)
|                                  |
|       HERO / STAGE PREVIEW       |  <- Central focal art (no clutter)
|                                  |
|       [   ▶  P L A Y   ]         |  <- Dominant high-saturation CTA (green/gold)
+----------------------------------+
| [Shop] [Gear] [PLAY*] [Upgr] [Evt]| <- 5-tab bar (active tab 1.25x wider + lifted)
+----------------------------------+
```
- **Currency bar:** Soft currency (gold/coins) + Hard currency (gems/diamonds with green `+`) + Energy/Stamina (optional).
- **Red-dot badges:** Use vibrant red (`#FF3B30`) circles in the top-right corner of tabs/buttons ONLY when an actionable free reward or affordable upgrade exists.

### C. Dual-Thumb Action / Shooter / MOBA HUD (Landscape)
*Refs: `brawl-stars`, `genshin-impact`, `mobile-legends`, `dead-cells`, `asphalt-legends`*
```
+----------------------------------------------------+
| [Minimap/HP]      [Timer / Score]     [Speed][||]  |
|                                                    |
|                                                    |
|    (   Move   )                    (Skill2)        |
|    (  Stick   )             (Skill1)    (Ult)      |
|                                    ( ATTACK )      |
+----------------------------------------------------+
```
- Right-hand abilities follow a **quarter-circle thumb arc** around the primary Attack button (largest button in bottom-right corner).
- Use `40–70%` opacity translucent silhouettes over 3D worlds (`genshin-impact`, `pubg-mobile`, `asphalt-legends`) so the arena stays visible.

### D. 3-Card Roguelite Upgrade Modal
*Refs: `archero`, `survivor-io`, `squad-busters`, `vampire-survivors`*
- Dim background `65–75%` black (`rgba(0,0,0,0.7)`).
- Bold ribbon/banner header at top (`Choose an Upgrade!`).
- **3 equal cards** side-by-side (portrait) or centered row (landscape): large iconic illustration (60% of card), 2–3 word title, 1 short line of effect text (never paragraphs), rarity-colored border (Common=grey/green, Rare=blue, Epic=purple, Legendary=gold).
- Optional single bottom button (`Reroll` with ad/coin icon).

### E. Match-3 / Puzzle HUD (Portrait)
*Refs: `royal-match`, `candy-crush-saga`, `homescapes`, `merge-mansion`*
- Top bar: Left = **Goal/Target icons with remaining counts** (turns into green checkmark on 0); Right = **Oversized Moves/Timer badge**.
- Center: High-contrast board frame darker than tiles so pieces pop.
- Bottom: 3–4 circular booster buttons with count pills (`+` when 0).

### F. 4X / Survival / Base-Builder HUD
*Refs: `whiteout-survival`, `last-war-survival`, `clash-of-clans`, `rise-of-kingdoms`*
- Top: Compact dark translucent resource strip + optional focal status pill breaking the bottom edge (e.g., `whiteout-survival` temperature badge).
- Bottom-left: Persistent **single-line quest bar** (`Upgrade Furnace Lv.4 ->`) that teleports/highlights the next action.
- Bottom-right: Collapsible menu drawer or primary Action/Build button.

### G. Card / Deckbuilder / Strategy HUD
*Refs: `balatro`, `marvel-snap`, `clash-royale`, `slay-the-spire`*
- Color-code core math unambiguously (e.g., `balatro`: Blue Chips × Red Mult; `clash-royale`: Purple Elixir; `marvel-snap`: Blue Energy + Orange Power).
- Keep `END TURN` / primary commit button unmistakably separated in the bottom-right, pulsing when no valid moves remain.

### H. Shop / Offer Grid & Modal
*Refs: `brawl-stars`, `royal-match`, `whiteout-survival`, `clash-royale`*
- Group into clear sections: **Featured / Daily Free** (top, drives daily opens) -> **Bundles** (anchor pricing with `BEST VALUE` / `800% VALUE` ribbon on hero card) -> **Currency Packs** (3-column grid, progressively larger icon art from left to right).
- Never use raw plain text for prices — put price inside a tactile green/gold purchase pill button.

---

## 3. Color Systems, Contrast & Visual Hierarchy

### The 60-30-10 Game UI Rule
- **60% Surface / Canvas:** Low-saturation dark slate (`#131A26`–`#1E293B`), deep teal (`#0B3B49`), or warm cream (`#F5EFE6`) so game objects and UI accents pop.
- **30% Panels & Containers:** Elevated cards/headers slightly lighter (dark UI) or tinted (light UI) with clear 1–3px border separation.
- **10% High-Saturation Action Accents:** Reserved strictly for clickable CTAs, active tabs, and rewards:
  - Primary Go / Play / Buy: **Emerald Green** (`#22C55E` / `#2ECC71`) or **Vibrant Gold** (`#F59E0B` / `#FFD100`).
  - Secondary / Info / Upgrade: **Bright Azure** (`#2563EB` / `#38BDF8`).
  - Danger / Close / Notification: **Punchy Red** (`#EF4444` / `#FF3B30`).
  - Premium / Epic / Hard Currency: **Royal Purple / Magenta** (`#A855F7` / `#EC4899`).

### Universal Rarity Ramp (Never Break Player Expectations)
1. **Common:** `#94A3B8` (Slate / Grey)
2. **Uncommon:** `#22C55E` (Green)
3. **Rare:** `#3B82F6` (Blue)
4. **Epic:** `#A855F7` (Purple)
5. **Legendary / Mythic:** `#F59E0B` -> `#EF4444` (Gold / Crimson)

### Legibility Over Busy Gameplay
- Any text directly over gameplay MUST have **either**:
  - A dark outline/stroke (`2–4px` at 1080p) + `2px` hard drop shadow (`rgba(0,0,0,0.65)`), OR
  - A dark translucent pill backdrop (`rgba(10, 15, 25, 0.65)`, `8–16px` horizontal padding, rounded corners).

---

## 4. Typography & Number Formatting

- **Two-font limit:**
  1. **Display / Headers / Buttons:** Heavy geometric or stylized bold font (e.g., *Lilita One*, *Fredoka*, *Rubik Black*, *Teko*, *Chakra Petch* depending on genre), uppercase for short CTAs (`PLAY`, `CLAIM`, `UPGRADE`).
  2. **Body / Stats / Timers:** Clean legibility sans-serif (*Inter*, *Montserrat*, *Nunito*, *Roboto*), bold/semibold for small mobile sizes.
- **Minimum readable font sizes (at 1080p reference):**
  - Body / descriptions: `>= 28px` (never tiny desktop text!)
  - Button labels: `36–52px`
  - HUD counters / scores: `40–72px`
- **Tabular numbers & abbreviations:** Use monospace/tabular numerals for timers and rolling counters so digits don't jitter horizontally. Abbreviate large values cleanly: `1.2K`, `45.8K`, `3.4M`, `1.2B`.

---

## 5. Tactile Component Craft (Avoiding "Programmer UI")

What makes top mobile game UI look polished instead of flat default engine widgets:
1. **3D Bottom Lip (Tactile Depth):** Every primary button gets a darker `4–8px` bottom border/shadow (`border_width_bottom = 6` in Godot `StyleBoxFlat`) plus a subtle top inner highlight (`1–2px` bright translucent line). On press, shift content down `3–4px` and reduce bottom lip to `2px`!
2. **Consistent Corner Radius:** Pick one visual language and keep it everywhere:
   - *Casual / Arcade / Hybrid:* Chunky rounded (`16–24px` panels, `14–20px` buttons, full pills for currency bars).
   - *Tactical / Sci-Fi / Racing:* Sharp or chamfered (`0–6px` corners, optional `-8°` to `-12°` skew).
3. **Layered Panel Framing:** Never drop raw text on a flat solid rectangle. Use: Outer subtle shadow -> Dark border (`2–3px`) -> Subtle vertical gradient fill (top 8% brighter than bottom) -> Inner padding (`16–24px`).
4. **Icon + Number > Word + Number:** Replace `Coins: 346` with `[CoinIcon] 346`. Replace `Health: 100` with `[HeartIcon] 100` or a segmented bar.
5. **Button State Matrix:** Always define 4 clear states:
   - *Default:* Full saturation + 3D bottom lip.
   - *Pressed:* Scale `0.94`, darker tint, bottom lip collapsed.
   - *Disabled / Unaffordable:* Desaturated grey (`#475569`), cost text turned red (`#EF4444`) if player lacks currency.
   - *Highlight / Ready:* Gentle idle scale pulse (`1.0 -> 1.04`, 1.4s loop) or diagonal sheen sweep every 3s.

---

## 6. Juice, Micro-Interactions & Animation Timings

- **Button Tap:** `0.06s` ease-out scale down to `0.92`, `0.14s` back-out spring to `1.0` (overshoot `~1.05`) + crisp click SFX + light haptic.
- **Modal Open:** Backdrop fades `0 -> 0.7` in `0.15s`; panel pops from `scale 0.8 -> 1.0` in `0.22s` with `TRANS_BACK / EASE_OUT`.
- **Modal Close:** `0.14s` `scale 1.0 -> 0.88` + alpha `1 -> 0` (closing is always faster than opening).
- **Reward Fly-to-HUD:** Spawn 5–8 icons at tap/chest origin -> scatter `0.15s` -> bezier arc to top currency bar `0.35s` -> pulse currency icon `1.2x` + roll counter number up smoothly.
- **Damage / Score Popups:** Pop `0.6 -> 1.2 -> 1.0` in `0.15s`, float up `40–60px` and fade out over `0.5s`.

---

## 7. Quick Engine Implementation Cheat-Sheet

### Godot 4 (`Control` / `Theme`)
- **Safe Area:** Query `DisplayServer.get_display_safe_area()` and apply margins to a root `MarginContainer` wrapping all HUD/menus.
- **Tactile Buttons without PNGs:** Use `StyleBoxFlat` with `corner_radius_* = 18`, `border_width_bottom = 8` (darker shade of bg), `shadow_size = 6`, `shadow_offset = Vector2(0, 4)`, and `content_margin_*` for padding. Swap to `border_width_bottom = 2` on `pressed` style!
- **Outlined Text:** `LabelSettings` with `outline_size = 6`, `outline_color = Color(0,0,0,0.85)`, `shadow_offset = Vector2(0, 3)`.
- **Responsive Pivot for Juice:** Set `pivot_offset = size / 2` before tweening `scale` with `Tween.TRANS_BACK` + `Tween.EASE_OUT`.

### Unity (uGUI / UI Toolkit)
- **Safe Area:** Apply `Screen.safeArea` to a `SafeAreaPanel` `RectTransform` (`anchorMin = safeArea.position / screenSize`, `anchorMax = (safeArea.position + safeArea.size) / screenSize`).
- **Canvas Scaler:** `Scale With Screen Size`, `1080×1920` (portrait) or `1920×1080` (landscape), `Match = 0.5`.
- **9-Slice:** Set sprite `Border` in Sprite Editor and Image type to `Sliced` for all buttons/panels so corners stay crisp at any size.
