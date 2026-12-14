# wild_encounter_fleer

Resolves an ordinary wild (non-trainer) battle by running away in a single delegated call. It returns once the overworld is restored, so the caller can resume navigation immediately.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current wild battle (Safari or normal) using A, DOWN, RIGHT, A and return to the overworld.

## Returns when

Return once context == overworld after a successful escape, reporting coordinates and lead HP. Instead return 'trainer_battle', 'needs_battle_handler', or 'not_in_battle' when those conditions apply.

## Instructions

Flee wild encounters with minimal steps.

First identify the battle menu type from the screen text:
- Safari Zone menu: BALL (top-left), BAIT (top-right), THROW ROCK (bottom-left), RUN (bottom-right).
- Normal menu: FIGHT, PKMN, ITEM, RUN, with RUN at bottom-right.

In both menus, pressing DOWN then RIGHT puts the cursor on RUN no matter where it started. So once the menu is visible, send a single press_buttons of [DOWN, RIGHT, A]. Do not spend a step checking the cursor.

If intro or 'is eating/angry' text is showing, include A presses first: [A, DOWN, RIGHT, A].

After 'Got away safely!', press A once and confirm context=overworld.

If you are still in battle (failed escape), repeat. Trainer battles cannot be fled; return immediately.
