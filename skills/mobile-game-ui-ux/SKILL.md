---
name: mobile-game-ui-ux
description: Design, implement, or review mobile video game UI/UX, including gameplay HUDs, menus, touch controls, navigation, and screen flows. Use for thoughtful screen layouts, usability improvements, and visual polish grounded in a game's mechanics; not for general website design.
---

# Mobile Game UI/UX

Make interfaces that support the player's decisions, feel native to the game's art direction, and remain comfortable on a real phone. Thoroughness means resolving interactions and states, not adding more controls or documentation. Work in the user's language; follow the project's localization conventions for game text.

## Establish the design context

Read project instructions, relevant game design documents, current screens, and existing UI components before proposing changes. Respect the game's rules, economy, progression, and established art direction. Surface conflicts with source documents before changing behavior.

Determine the screen's player goal, core loop, orientation, target phones, expected grip, session length, and engine/UI framework from available evidence. Ask only for missing information that materially changes the design; otherwise state reasonable assumptions and proceed. Do not impose portrait orientation, bottom navigation, or a generic app dashboard on every game.

Choose the requested scope: design/specification, implementation, or review. A design request does not automatically authorize changing the game. An implementation request should result in working UI and verification, not only advice.

## Design from decisions to layout

1. Trace the player journey: entry → understand the situation → choose → act → see the result → continue or leave. Include return paths and interruptions. Identify friction before decorating.
2. List the information needed for each decision. Separate persistent gameplay information, contextual information, and optional detail. Keep rare actions accessible without giving them equal prominence to frequent actions.
3. Define the primary action for each decision context. During gameplay, preserve visibility of threats, targets, characters, and intended tap areas. In menus, make the next useful action and its consequence apparent.
4. Place controls according to frequency, reach, precision, and occlusion. Account for handedness and gesture conflicts where relevant. Do not claim that one fixed thumb zone works for every device and grip.
5. Build a coherent visual language: typography roles, spacing rhythm, surfaces, contrast, button hierarchy, icon language, and feedback. Reuse existing components where suitable. Let the game's materials, shapes, palette, and fantasy inform the UI without sacrificing legibility.
6. Resolve states and transitions before calling the design complete. Read [interaction-patterns.md](references/interaction-patterns.md) for relevant game interactions, and [validation.md](references/validation.md) before implementation handoff or final review.

For each significant element, be able to explain: why it is needed now, why it sits there, what happens when used, and how the player recognizes the result. Merge, defer, or remove elements with no useful answer. Do not produce a written inventory for every decorative element.

## Mobile constraints

- Separate visible artwork from its touch target. Tiny pixel icons can have generous invisible hit areas, but adjacent targets must not overlap or steal gameplay input.
- Express layout in the project's logical UI units, anchors, and constraints. Do not confuse texture pixels, physical screen pixels, dp/pt, or game reference resolution. If exact platform requirements are needed, verify current official guidance rather than inventing a universal pixel minimum.
- Respect safe areas, cutouts, rounded corners, system gesture regions, and the on-screen keyboard. Decide explicitly how extra width or height is used; avoid stretching artwork or exposing unintended gameplay.
- Evaluate readability at phone size. Keep important quantities readable during motion and on varied backgrounds. Do not solve crowding by shrinking all text.
- Make meaning available beyond color alone. Use text, shape, icon, state, or animation together. Consider reduced motion, scalable text, and alternative controls when relevant to the audience and project.
- Localize layouts as well as strings: long labels, number formats, abbreviations, and supported writing directions. Choose a deliberate overflow strategy; do not truncate prices or critical consequences ambiguously.
- Keep ordinary repeated actions fast. Reserve confirmation for costly, destructive, or difficult-to-reverse actions. Present costs and outcomes before commitment; avoid deceptive urgency, disguised ads, and accidental purchase paths.

## Deliver the requested result

For design work, provide a concrete layout or wireframe where useful, key navigation, important states, reusable component rules, and implementation constraints. Explain consequential placement choices briefly. Scale detail to the request; a single button adjustment does not need a full design document.

For reviews, prioritize observable problems by player impact. Describe the situation, consequence, and specific correction. Distinguish observed defects from hypotheses requiring player testing. Avoid arbitrary numerical beauty scores.

For implementation, use the actual engine and established framework. Keep game logic in its existing layer. Use project-approved art workflows; generated mockups do not replace functional text, layout, hit testing, or accessibility. Read the relevant engine/UI skill when available, and follow project rules for editor operations.

Inspect the rendered result, exercise the main interaction, and fix discovered problems before completion. Report what was checked and what remains unverified. If only screenshots are available, review visual hierarchy and visible states without claiming to have verified touch behavior or usability with real players.
