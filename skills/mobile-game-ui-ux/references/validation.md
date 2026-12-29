# Validation and handoff

Select checks proportional to the changed interaction. A checklist pass is not evidence of player testing.

## Inspect the layout

Use the project's supported device range. Include a compact phone and a tall or wide extreme where relevant, with safe-area insets. Judge screenshots at intended physical viewing size as well as enlarged for rendering defects.

Check hierarchy, text contrast, clipping, spacing, consistent alignment, and visible selected/disabled states. In pixel art, inspect integer scaling and text treatment according to project rules; do not enforce pixel snapping on unrelated high-resolution UI.

Try long localized labels, large resource values, zero resources, and supported text scaling where applicable. Ensure important content survives keyboard appearance, scrolling, and safe-area adjustments. Avoid covering game objects needed for the current decision.

## Exercise the flow

Walk the principal player task from entry to exit. Check back/close, repeated actions, scrolling versus tapping, rapid taps, and interaction beneath panels. Test locked/unaffordable states and a relevant failure or interruption if the changed feature has one.

Verify touch target bounds and raycast/input routing in the running interface. Screenshots alone cannot establish reach comfort, latency, input correctness, or readability in motion. If a device is unavailable, state that emulator/editor checks are a partial substitute.

Use a simple real-player task when testing is available: give a goal without explaining the interface, observe hesitation and errors, and ask what the player expected. Do not fabricate research participants or measured improvements. Analytics and experiments should be proposed only when useful and within scope.

## Handoff detail

Supply enough information to implement without guessing consequential behavior:

- Screen goal, entry/exit, navigation, and primary interaction.
- Layout constraints, safe areas, scrolling, and adaptation to supported sizes.
- Components and their normal, pressed, selected, unavailable, and pending states as applicable.
- Labels, value formatting, cost/outcome visibility, and feedback.
- Required assets and localization keys following project conventions.
- Acceptance criteria tied to player tasks and the supported layouts.

For a small change, capture only the affected details. Label assumptions and unresolved dependencies. Keep a design proposal distinct from an implemented and verified result.
