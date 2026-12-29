# Game interaction patterns

Read the sections relevant to the current screen. These are decision criteria, not a requirement to add every feature.

## Gameplay HUD and touch controls

Map gameplay tap, drag, hold, swipe, and multi-touch regions before placing UI. Ensure HUD interaction does not also trigger the world beneath it. Distinguish a tap from a drag and handle release outside the control, interrupted touches, and app suspension where applicable.

Keep frequent controls reachable without covering the action. For fast games, examine simultaneous inputs and finger occlusion; for idle games, examine repeated taps, upgrades, and long-session fatigue. Use a fixed control position when muscle memory matters. Support alternate placement only when justified rather than adding a customization system by default.

Show persistent resources only when they inform current decisions. Use contextual labels and previews near the relevant action. Do not display interactive buttons through fog, locked content, or overlays unless deliberately part of the design.

## Navigation and overlays

Choose navigation that follows the game's destinations and frequency of switching. Persistent tabs suit peer destinations; a contextual panel suits a local task; a full screen suits a focused, information-heavy task. Do not nest dialogs when a simple step or replacement panel communicates the flow better.

Make the current location, selected tab, close/back behavior, and underlying game behavior predictable. Specify whether time continues while menus are open. Handle system back consistently with the project's platform conventions. Return to the previous useful context, preserving scroll and selection where helpful.

An overlay must block input to covered controls and avoid stranding keyboard or controller focus when those inputs are supported. Dismissing a panel must not also activate the scene below it.

## Upgrades, crafting, inventory, and rewards

Place the cost, currency, current state, and meaningful result close to the action. Show an unaffordable or unavailable state with its reason and a useful next step. Distinguish locked, empty, loading, and disabled states.

For upgrades, show a comprehensible before/after benefit rather than only a level increment. For inventory, expose the attributes needed for comparison; preserve selection and scroll during repeated actions. Introduce sorting or filtering only when the actual collection warrants it.

For timed actions, distinguish queued, running, finished, and collected. Explain storage limits or lost progress before the player commits. For rewards, make the amount and receipt clear without slowing every repeated action with a blocking celebration.

Prevent repeated submissions or duplicate claims while an operation is pending. Present success only after the underlying operation succeeds; provide a recoverable failure state when applicable.

## Onboarding, ads, and purchases

Teach the next meaningful action at the moment it becomes useful. Keep instructions close to their target, allow reading time, and avoid obstructing the control being taught. Do not invent mandatory tutorials for already obvious interactions.

Separate free claims, rewarded ads, soft-currency spending, and real-money purchases visually and verbally. State what is paid, what is received, and any material limit. Handle cancellation, unavailable ads, pending transactions, and failed connections when those systems are in scope. Preserve the player's progress and context on return.

## Feedback and motion

Use immediate pressed/selected feedback, a clear result, and optional sound or haptics consistent with settings. Motion should explain a change, guide attention, or celebrate proportionally. Avoid constant competing pulses and bouncing badges. Important information must remain understandable when sound, haptics, or motion are disabled.
