#!/usr/bin/env python3
"""Query the mobile game UI reference library by screen type, genre, orientation, tone, or keyword."""

import argparse
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "references"
DB_PATH = BASE / "games_100.json"


def main():
    parser = argparse.ArgumentParser(description="Search mobile game UI references and real UI screenshots")
    parser.add_argument("--screen", choices=["menu", "shop", "hud", "upgrade", "modal", "settings", "other"],
                        help="Filter by exact UI screen type (menu, shop, hud, upgrade, modal, settings)")
    parser.add_argument("--genre", help="Filter by genre (e.g. arcade, puzzle, action-shooter, rpg-gacha, strategy-td)")
    parser.add_argument("--orientation", choices=["portrait", "landscape"], help="Filter by orientation")
    parser.add_argument("--tone", choices=["dark", "balanced", "light"], help="Filter by visual tone")
    parser.add_argument("--search", help="Keyword search across name, style, HUD pattern, and takeaways")
    parser.add_argument("--with-shots", action="store_true", help="Only return games with real local UI screenshots")
    parser.add_argument("--limit", type=int, default=6, help="Max games to show (default: 6)")
    parser.add_argument("--list-genres", action="store_true", help="List available genres and counts")
    parser.add_argument("--list-screens", action="store_true", help="List available real UI screenshot counts by screen type")
    args = parser.parse_args()

    games = json.loads(DB_PATH.read_text(encoding="utf-8"))

    if args.list_genres:
        counts = {}
        for g in games:
            counts[g["genre"]] = counts.get(g["genre"], 0) + 1
        for k, v in sorted(counts.items(), key=lambda x: -x[1]):
            print(f"{k:18s} {v}")
        return

    if args.list_screens:
        counts = {}
        for g in games:
            for s in g.get("screens", []):
                key = f"{s['type']} ({s['orientation']})"
                counts[key] = counts.get(key, 0) + 1
        for k, v in sorted(counts.items()):
            print(f"{k:24s} {v}")
        return

    matches = []
    for g in games:
        screens = g.get("screens", [])
        if args.screen:
            screens = [s for s in screens if s["type"] == args.screen]
            if not screens:
                continue
        elif args.with_shots and not screens:
            continue
        if args.genre and args.genre.lower() not in g["genre"].lower():
            continue
        if args.orientation:
            if screens:
                screens = [s for s in screens if s["orientation"] == args.orientation]
                if not screens:
                    continue
            elif g["orientation"] != args.orientation:
                continue
        if args.tone and g["tone"] != args.tone:
            continue
        if args.search:
            haystack = " ".join([
                g["name"], g["slug"], g["genre"], g["art_style"],
                g["hud_pattern"], g["nav_pattern"], g["button_style"],
                g["monetization_ui"], g["key_takeaway"],
                " ".join(s["label"] for s in g.get("screens", [])),
            ]).lower()
            if not all(tok in haystack for tok in args.search.lower().split()):
                continue
        matches.append((g, screens))

    # Always sort games with real UI screenshots first
    matches.sort(key=lambda pair: (0 if pair[1] else 1, -len(pair[1]), pair[0]["name"]))

    print(f"Found {len(matches)} matches (showing up to {args.limit}):\n")
    for g, screens in matches[: args.limit]:
        print(f"=== {g['name']} ({g['slug']}) ===")
        print(f"  Genre: {g['genre']} | Orientation: {g['orientation']} | Tone: {g['tone']}")
        if g.get("dominant_colors"):
            print(f"  Palette: {', '.join(g['dominant_colors'])}")
        print(f"  Takeaway: {g['key_takeaway']}")
        if screens:
            for s in screens:
                print(f"  [{s['type']:8s} | {s['orientation']:9s}] {s['label']}: {BASE / s['path']}")
        else:
            print("  Screenshots: (text pattern note only; pass --with-shots or --screen <type> for real captures)")
        print()


if __name__ == "__main__":
    main()
