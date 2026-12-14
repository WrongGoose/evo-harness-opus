# wild_encounter_fleer

Resolves an ordinary wild (non-trainer) battle by running away in a single delegated call. It returns once the overworld is restored, so the caller can resume navigation immediately.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current wild battle and return to the overworld in one call.

## Returns when

Return once context == overworld after a successful escape, reporting coordinates and lead HP. Instead return 'trainer_battle', 'needs_battle_handler', or 'not_in_battle' when those conditions apply.

## Instructions

Flee a wild battle in a single invocation.

1. Press A to advance the opening text ('Wild X appeared!', 'Go! Y!') until the FIGHT/PKMN/ITEM/RUN menu is visible.
2. Read the cursor position. From FIGHT, press DOWN, RIGHT to reach RUN, then A.
3. If the screen shows "Can't escape!", repeat RUN. If HP drops below 30%, consider switching or using an item instead.
4. Press A to dismiss 'Got away safely!' and confirm the context is back to overworld.
5. Do not flee trainer battles: this is impossible. Report back immediately if the opponent is a trainer.
6. If the wild Pokémon is shiny, a needed catch target, or the orchestrator requested a catch, report instead of fleeing.
