# Mobile Game UI Reference Catalog

- **Real full-screen UI captures (menus, shops, HUDs, upgrades, modals, settings):** **33 games / 198 screenshots** (auto-cropped, zero marketing banners).
- **Additional analyzed top mobile games (patterns & text notes):** **88 games** (total **121** games).

Use `python3 ~/.agents/skills/mobile-game-ui/scripts/find_refs.py --screen menu --orientation portrait` to get exact local screenshot paths to inspect via `read_file`.

## Games with Real Categorized UI Screenshots

| Game | Genre | Orient | Tone | Available UI Screens |
|---|---|---|---|---|
| **Brawl Stars** (`brawl-stars`) | action-shooter | landscape | balanced | hud, menu, modal, settings, shop (6) |
| **Call of Duty®: Mobile** (`cod-mobile`) | action-shooter | landscape | balanced | hud, menu, modal, settings, shop, upgrade (6) |
| **Ball x Pit** (`ball-x-pit`) | arcade | landscape | dark | hud, upgrade (6) |
| **Battlelands Royale** (`battlelands-royale`) | arcade | landscape | balanced | hud, shop (6) |
| **Felix the Reaper** (`felix-the-reaper`) | arcade | landscape | light | hud, modal, settings (6) |
| **Honkai Impact 3rd** (`honkai-impact-3rd`) | arcade | landscape | balanced | hud, menu, modal, settings, shop, upgrade (6) |
| **Thumper** (`thumper`) | arcade | landscape | dark | hud, menu, settings (6) |
| **Legends of Runeterra Mobile** (`legends-of-runeterra-mobile`) | card-deckbuilder | landscape | dark | hud, menu, modal, shop, upgrade (6) |
| **TFT: Teamfight Tactics** (`tft`) | card-deckbuilder | landscape | balanced | hud, menu, shop (6) |
| **League of Legends: Wild Rift** (`wild-rift`) | moba | landscape | balanced | hud, menu, modal, settings, upgrade (6) |
| **Hidden Folks** (`hidden-folks`) | puzzle | landscape | light | hud, menu, other, settings (6) |
| **Mini Metro** (`mini-metro`) | puzzle | landscape | light | hud, menu, settings (6) |
| **Asphalt Legends - Racing Game** (`asphalt-legends`) | racing-sports | landscape | dark | hud, menu, modal, settings, shop (6) |
| **KartRider Rush+** (`kartrider-rush`) | racing-sports | landscape | balanced | hud, menu, modal, upgrade (6) |
| **Need for Speed: No Limits** (`need-for-speed-no-limits`) | racing-sports | landscape | dark | hud, modal, settings, shop, upgrade (6) |
| **Rebel Racing** (`rebel-racing`) | racing-sports | landscape | balanced | hud, menu, modal, shop, upgrade (6) |
| **Genshin Impact** (`genshin-impact`) | rpg-gacha | landscape | balanced | hud, modal, shop, upgrade (6) |
| **Honkai: Star Rail** (`honkai-star-rail`) | rpg-gacha | landscape | dark | hud, menu, modal, settings, shop, upgrade (6) |
| **The Elder Scrolls: Blades** (`the-elder-scrolls-blades`) | rpg-gacha | landscape | balanced | hud, menu, modal, settings, upgrade (6) |
| **Bloons TD 6** (`bloons-td-6`) | strategy-td | landscape | dark | hud, menu, other, settings, shop, upgrade (6) |
| **Business Tour** (`business-tour`) | strategy-td | landscape | dark | menu, modal, other, settings, shop (6) |
| **Clash of Clans** (`clash-of-clans`) | strategy-td | landscape | balanced | hud, modal, settings, shop, upgrade (6) |
| **Dota Underlords Mobile** (`dota-underlords-mobile`) | strategy-td | landscape | balanced | hud, modal, shop, upgrade (6) |
| **Extraordinary Ones** (`extraordinary-ones`) | strategy-td | landscape | balanced | hud, menu, modal, settings, shop, upgrade (6) |
| **Toca Life World** (`toca-life-world`) | strategy-td | landscape | light | hud, menu, shop, upgrade (6) |
| **Florence** (`florence`) | arcade | portrait | light | menu, modal, settings (6) |
| **Knighthood** (`knighthood`) | arcade | portrait | balanced | hud, modal, settings, upgrade (6) |
| **Dr. Mario World** (`dr-mario-world`) | puzzle | portrait | dark | hud, modal, settings, upgrade (6) |
| **Monument Valley** (`monument-valley`) | puzzle | portrait | dark | hud, menu, modal (6) |
| **I’m Ping Pong King :)** (`im-ping-pong-king`) | racing-sports | portrait | light | hud, menu, modal (6) |
| **Mario Kart Tour** (`mario-kart-tour`) | racing-sports | portrait | dark | hud, menu, modal, settings, shop, upgrade (6) |
| **Clash Royale** (`clash-royale`) | strategy-td | portrait | balanced | hud, menu, modal, settings, shop (6) |
| **The Seven Deadly Sins: Grand Cross** (`the-seven-deadly-sins-grand-cross`) | strategy-td | portrait | dark | hud, modal, shop, upgrade (6) |

## Additional Top Mobile Games (UI Pattern Notes)

| Game | Genre | Orient | Key UI Takeaway |
|---|---|---|---|
| **Boom Beach: War Strategy Game** | 4x-survival | landscape | Crisp tropical Supercell UI: top-center stacked wood/stone/iron/gold bars, bottom-left map compass, clean translucent gunboat ability bar in battle. |
| **Evony** | 4x-survival | portrait | High-density 4X conversion UI: bright golden event ribbons, persistent quest guidance bar, bold multi-tier bundle cards with % value tags. |
| **Hay Day** | 4x-survival | landscape | Warm tactile farm UI: zero clutter on canvas, radial pop-out crop/tool wheel on tap, clean top-right coin/diamond/XP bar. |
| **Last War:Survival** | 4x-survival | portrait | Urgency-driven hybrid 4X UI: bold red notification dots, persistent bottom quest bar guiding next tap, clear green upgrade CTAs. |
| **Rise of Kingdoms** | 4x-survival | landscape | Rich parchment/gold strategy HUD: top-left governor power/VIP, top-right 4 resources + gems, collapsible bottom-right menu drawer to keep map open. |
| **State of Survival: Zombie War** | 4x-survival | landscape | Gritty survival dark-olive HUD: left quest tracker with instant 'Go' CTA, top resource bar, clear alliance help floating button. |
| **Township** | 4x-survival | portrait | Friendly bright town-builder UI: rounded cream modals, clear ingredient count badges (e.g. 2/3 in red vs green), uncluttered bottom-left/right action buttons. |
| **Whiteout Survival** | 4x-survival | portrait | Top-grossing 4X portrait HUD: compact dark-blue top resource bar + focal frosted temperature badge, world-space build timers, elevated gold-bordered bottom cards. |
| **Brawl Stars** | action-shooter | landscape | Chunky juicy Supercell UI: big bright character cards, clear gem counter top-center, turbo boost button bottom-right, readable chest-pick 3-card popup. |
| **Dead Cells** | action-shooter | landscape | Dark atmospheric pixel-art HUD: crisp bottom-left HP bar + gold/cells, bottom-right arc of attack/roll/skill circular buttons with cooldown radial wipes. |
| **Free Fire: Winterlands** | action-shooter | landscape | High-contrast accessible shooter HUD optimized for small screens: oversized translucent fire/jump/crouch buttons, clean top-left minimap. |
| **Mech Arena - Shooting Game** | action-shooter | landscape | Sci-fi slanted HUD with cyan/orange contrast: twin weapon cooldown buttons left/right of fire thumb, top capture-point status strip. |
| **PUBG MOBILE** | action-shooter | landscape | Customizable high-density tactical HUD: translucent dark buttons, top compass, top-right minimap, bottom-center weapon slots, ergonomic dual-thumb fire/aim. |
| **Shadow Fight 4: Arena** | action-shooter | landscape | Sleek dark martial-arts HUD: top fighting-game dual HP + shadow energy bars, clean bottom-left directional pad & bottom-right strike/kick/shadow buttons. |
| **Soul Knight Prequel** | action-shooter | landscape | Pixel-clean roguelike HUD: top-left HP/Armor/Energy bars, top-right minimap, bottom-right attack + skill + weapon-switch cluster. |
| **Standoff 2** | action-shooter | landscape | Clean minimalist tactical FPS HUD: sharp monochrome icons, top-center round timer & score, bottom-right weapon/ammo strip. |
| **Crossy Road** | arcade | portrait | Zero-chrome voxel UI; giant outlined white score top-left, floating minimal corner icons, instant tap-anywhere to restart. |
| **Fruit Ninja®** | arcade | landscape | Diegetic dojo wood/scroll UI; top-left sliced score with fruit icon, top-right 3 red X lives indicators, zero buttons obstructing swipe playfield. |
| **Geometry Dash** | arcade | landscape | Ultra-minimal in-game HUD (optional top progress bar + pause); vibrant neon bevel menu buttons with iconic big green Play triangle center. |
| **Jetpack Joyride** | arcade | landscape | Crisp industrial comic HUD; top-left distance/best/coins stack, top-center mission toast popups, tactile yellow/red mission & stash cards. |
| **Knife Hit** | arcade | portrait | Ultra-clean deep teal bg; top-left score, top-center stage dots + boss sword icon, top-right apple currency; bottom-left vertical remaining-knives silhouette stack (spent=dark, ready=bright cyan). |
| **Subway Surfers** | arcade | portrait | Chunky comic-bevel UI; top-right score + multiplier pill, top-left coin/hoverboard counters, massive bright green PLAY button on live 3D start screen. |
| **Temple Run 2** | arcade | portrait | Weathered stone/gold thematic frame; top-left power meter fill bar, top-right distance & coin counters, pause button safely tucked top-right. |
| **Vampire Survivors** | arcade | portrait | Retro pixel-framed dark panels; top-full-width XP bar, top-left weapon/passive icon grid (6+6), crisp high-contrast gold & kill counters. |
| **Balatro** | card-deckbuilder | landscape | Masterclass high-contrast math HUD: left dark sidebar with unmistakable Blue Chips × Red Mult boxes, Hands/Discards counters, crisp neon-lit poker table. |
| **Hearthstone** | card-deckbuilder | landscape | Tactile tavern wood/stone UI: bottom fan card hand, right-edge glowing END TURN button + mana crystal bar, unmistakable green playable card glow. |
| **MARVEL SNAP - Hero Card Game** | card-deckbuilder | landscape | Benchmark portrait card UI: 3 vertical location lanes center, bottom curved card hand, bottom-center glowing energy orb, bottom-right END TURN button, top SNAP cube. |
| **Slay the Spire+** | card-deckbuilder | landscape | Readable dark-fantasy deckbuilder HUD: top single-row relic/HP/gold/floor bar, bottom-left glowing energy orb + draw pile, bottom-right END TURN + discard pile. |
| **Yu-Gi-Oh! Master Duel** | card-deckbuilder | landscape | Sleek dark-tech card duel UI: glowing cyan/red LP bars in opposite corners, clear phase indicator right, crisp card-preview inspector on left. |
| **8 Ball Pool™** | casual-social | landscape | Precision sports HUD: top-center player vs player ball-type tracker + turn timer bar, left-edge vertical power-slider cue gauge. |
| **Among Us!** | casual-social | landscape | Clean high-contrast dark translucent HUD; top-left collapsible task list, bottom-right context-sensitive giant USE/REPORT/KILL buttons. |
| **Coin Master** | casual-social | portrait | Massive bottom-center SPIN button, top spin-energy bar + coin total, bold red-badge notification dots driving village upgrades. |
| **Ludo King** | casual-social | portrait | Classic high-contrast 4-color quadrants, corner player avatars with animated turn highlight and dice tray. |
| **MONOPOLY GO!** | casual-social | portrait | Dopamine-optimized portrait hub: giant red/green bottom-center ROLL button with multiplier pill, top stacked event milestone bars, peripheral timed-event icons. |
| **Plato: Fun Multiplayer Games** | casual-social | portrait | Chat-first social app UI: clean dark/light card feed, bottom 4-tab bar, instant game-invite cards inside chat threads. |
| **Stumble Guys** | casual-social | landscape | Bright chunky party-game UI; top-left qualified counter (e.g. 8/16), bottom-left joystick, bottom-right large Jump/Emote buttons. |
| **UNO!™** | casual-social | landscape | Vibrant red/gold casino-casual UI; fan-shaped bottom card hand, big pulsing UNO callout button right, clear turn direction arrows. |
| **Archero** | hybrid-casual | portrait | Gold-standard hybrid-casual UI: 5-tab bottom nav (Shop/Gear/World/Talents/Events), 3-card roguelite ability modal with amber banner and high-contrast vector icons, top XP bar. |
| **Mob Control** | hybrid-casual | portrait | Hybrid-casual portrait lobby with live cannon preview, top 3-currency bar, chunky blue/green upgrade cards with instant level progress bars. |
| **Survivor!.io** | hybrid-casual | portrait | High-energy comic stroke UI; floating damage numbers with heavy outlines, top-center survival timer + boss HP bar, 3-card skill select modal with star evolution icons. |
| **Helix Jump** | hyper-casual | portrait | Hyper-casual minimalism: top-center level progress bar with current/next level circles, large translucent score, zero unnecessary buttons. |
| **Hole.io - Original Hole Game** | hyper-casual | portrait | Compact top-right live leaderboard (top 3 + player highlight), top-center countdown timer, crisp floating '+1' world popups. |
| **Stack** | hyper-casual | portrait | Peak minimalist typography: single giant light-weight centered score number over pastel gradient canvas; zero clutter. |
| **AdVenture Capitalist Tycoon** | idle-sim | portrait | Playful money-green tycoon UI: vertical list of business cards with filling progress bars, buy-multiplier toggle (x1/x10/x100/Max) top-right. |
| **Eatventure** | idle-sim | portrait | Ultra-clean hybrid-idle UI: uncluttered top coin/gem bar, world-space circular upgrade arrows with red-dot badges, bottom-right station upgrade drawer. |
| **Egg, Inc.** | idle-sim | portrait | Clean flat-vector idle UI: giant red hold-to-hatch button bottom-center, top cash/sec & egg-value bar, crisp white slide-up research/hab/vehicle sheets. |
| **Legend of Slime: Idle RPG** | idle-sim | portrait | Split-screen idle RPG: top 45% live auto-battle canvas, bottom 55% tabbed stat/gear/companion upgrade list with hold-to-level green buttons. |
| **My Singing Monsters** | idle-sim | landscape | Playful organic fantasy UI: chunky wood/leaf frames, bottom-right Market/Monsters/Map buttons, clean top currency bar. |
| **Plague Inc.** | idle-sim | landscape | Clinical biohazard red/dark-slate UI: top news ticker, bottom-left World/Disease buttons, bottom-right orange DNA points counter & infection/cure bars. |
| **Stardew Valley** | idle-sim | landscape | Warm pixel-parchment UI: left vertical scrollable inventory hotbar (thumb-friendly), top-right clock/day/gold box, bottom-right energy/HP vertical bars. |
| **The Sims™ FreePlay** | idle-sim | landscape | Clean translucent white/blue lifestyle UI: bottom-left active Sim switcher, top Simoleon/LP/SP bar, crisp icon-only circular action bubbles. |
| **Honor of Kings** | moba | landscape | Benchmark high-density competitive UI: ultra-clean lobby hierarchy, smooth hero skin showcase, responsive thumb-arc ability layout. |
| **Mobile Legends: Bang Bang.US** | moba | landscape | Refined mobile MOBA HUD: top-left minimap + quick-buy item popups, bottom-right radial arc of 3 skills + basic attack + cancel-cast zone. |
| **2048** | puzzle | portrait | Classic warm-beige minimalist grid; color-coded tile ramp from cream to gold, compact SCORE / BEST rounded boxes top-right. |
| **Block Blast！** | puzzle | portrait | Deep indigo board background for max block saturation; top-center large white score + crown high-score, zero distracting chrome. |
| **Candy Crush Saga** | puzzle | portrait | Glossy candy-pill UI; top-center target + moves banner, bottom lollipop/booster tray, winding saga map with bright level nodes. |
| **Cut the Rope: Physics Puzzle** | puzzle | portrait | Playful cardboard/rope theme; top-left 3 star slots filling in real time, top-right restart & pause icons out of swipe path. |
| **Gardenscapes** | puzzle | portrait | Nature-themed warm bevel panels, clear task-list tablet modal, glossy green primary CTAs with bottom-lip depth. |
| **Homescapes: Cafe Makeover** | puzzle | portrait | Clean white/cream rounded cards with soft shadows, clear star-task checklist modal, portrait match-3 HUD with top objectives & bottom boosters. |
| **Merge Mansion: Mystery Story** | puzzle | portrait | Portrait merge board with top customer-order bubbles showing exact target items + green 'Complete' tick button, bottom storage & info bar. |
| **Royal Match** | puzzle | portrait | Benchmark casual polish: warm wood/gold top bar with target counters + large bold moves count, bottom circular booster row, glossy emerald green PLAY button. |
| **Toon Blast** | puzzle | portrait | Super-bold cartoon bevels, oversized clear goal icons with checkmarks, vibrant blue/green/orange contrast hierarchy. |
| **Travel Town - Merge Adventure** | puzzle | portrait | Bright cream/teal merge HUD; horizontal scrollable order strip above grid, crisp item info strip at bottom with quick sell/bubble actions. |
| **Two Dots - Connect the Colors** | puzzle | portrait | Flat editorial illustration aesthetic; crisp thin progress bars, clean geometric sans typography, pastel palettes with clear accent targets. |
| **EA SPORTS FC Soccer Mobile 27** | racing-sports | landscape | Broadcast sports UI: top-left live scoreboard pill, bottom-left floating joystick, bottom-right Pass/Through/Shoot/Sprint circular action cluster. |
| **Golf Clash** | racing-sports | portrait | Precision portrait sports HUD: top-right wind compass ring, bottom-center pull-back accuracy needle, clean club & spin selector buttons. |
| **Gran Velocita - Real Driving** | racing-sports | landscape | Clean motorsport telemetry HUD: crisp minimal top-left position/lap/time, subtle translucent mirror/speedo, zero clutter over track. |
| **Hill Climb Racing 2** | racing-sports | landscape | Bold cartoon arcade racing HUD: bottom-left Brake & bottom-right Gas oversized pedals, top-center RPM/boost gauge & fuel bar with red warning flash. |
| **Brain Out** | rhythm-word | portrait | Playful whiteboard-sketch UI: clean white canvas, bold question header top, compact bottom hint/skip/restart icon bar. |
| **Cytus Ii** | rhythm-word | landscape | Futuristic neon scanline rhythm UI: sleek monochrome/cyan typography, clean top score/accuracy bar, bold graphic novel song-select covers. |
| **Magic Tiles 3** | rhythm-word | portrait | Ultra-clean 4-lane rhythm playfield: giant bold top-center score + combo multiplier, subtle 3-star progress bar, zero mid-screen clutter. |
| **Wordscapes** | rhythm-word | portrait | Calming nature-photo backdrop: crisp letter-tile crossword grid top half, circular swipe letter wheel bottom half (prime thumb zone), side hint/shuffle pills. |
| **AFK Arena** | rpg-gacha | portrait | Portrait idle-RPG benchmark: 5-tab bottom bar (Campaign/Dark Forest/Ranhorn/Heroes/Chat), big gold BATTLE button, bottom 5-hero portrait ultimates in combat. |
| **AFK Journey** | rpg-gacha | landscape | Painterly storybook portrait UI: warm parchment & soft gold accents, floating minimal quest tracker, clean bottom-nav tabs with red-dot guidance. |
| **Arknights** | rpg-gacha | landscape | Tactical minimalist sci-fi UI: sharp 0-2px corners, dark charcoal/white/orange palette, ultra-legible grid info, clean top speed/pause and bottom-right DP strip. |
| **Fate/Grand Order (English)** | rpg-gacha | landscape | Card-command RPG UI: bold bottom-right ATTACK button expanding into 5 command cards, crisp bottom 3-servant HP/NP percentage bars. |
| **RAID: Shadow Legends** | rpg-gacha | landscape | Dark ornate fantasy RPG UI: metallic gold borders, detailed rarity frames (blue/purple/gold), bottom-right turn-based skill bar with cooldown badges. |
| **Summoners War** | rpg-gacha | landscape | Classic gacha RPG HUD: bottom-right skill icons with clear elemental color coding, top-right 3x speed & auto-battle toggles. |
| **Wuthering Waves** | rpg-gacha | landscape | Sleek dark-glass action RPG HUD: translucent minimalist white icons, bottom-center forte gauge + HP, ergonomic bottom-right dodge/attack/echo/liberation arc. |
| **Zenless Zone Zero** | rpg-gacha | landscape | Bold street-pop / comic brutalist UI: high-contrast neon lime/orange/black, dynamic skewed cards, punchy kinetic transitions and oversized typography. |
| **Altos Odyssey** | sandbox-indie | landscape | Zen minimalist UI: ultra-clean thin sans typography, translucent top-right score/distance, fades out completely during flow state. |
| **Badland** | sandbox-indie | landscape | Diegetic atmospheric UI: virtually zero HUD during gameplay; clean silhouette icons and subtle pause button top-right. |
| **Limbo** | sandbox-indie | landscape | Pure zero-HUD immersion: no persistent on-screen icons; invisible left/right touch zones and subtle menu overlay only on pause. |
| **Minecraft** | sandbox-indie | landscape | Iconic utilitarian block HUD: bottom-center 9-slot hotbar with XP bar + hearts/hunger above, translucent touch d-pad & jump/action buttons. |
| **Roblox** | sandbox-indie | portrait | Platform discovery UI: clean dark-mode card grid with game thumbnails & player counts, standardized minimal top-left Roblox menu + chat icons in-game. |
| **Terraria** | sandbox-indie | landscape | Customizable dual-stick pixel HUD: top-left 10-slot hotbar, top-right hearts/mana/minimap, translucent bottom-left/right action pads. |
| **Kingdom Rush Tower Defense TD** | strategy-td | landscape | Hand-crafted parchment & wood UI: top-left lives/gold/wave badge, bottom-left hero & spell cooldown buttons, radial context ring on tower tap. |
| **Plants vs. Zombies™ 2** | strategy-td | landscape | Playful lawn-framed UI: left vertical seed-packet tray with cooldown curtains, top-left sun counter, bottom-right plant-food slots & fast-forward. |