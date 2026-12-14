# wild_encounter_fleer

Resolves an ordinary wild (non-trainer) battle by running away in a single delegated call. It returns once the overworld is restored, so the caller can resume navigation immediately.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current wild battle and return to the overworld, reporting the current coordinates.

## Returns when

Return once context == overworld after a successful escape, reporting coordinates and lead HP. Instead return 'trainer_battle', 'needs_battle_handler', or 'not_in_battle' when those conditions apply.

## Instructions

Flee wild battles efficiently in one invocation. Advance the intro text with A until the FIGHT/PKMN/ITEM/RUN menu appears. Move the cursor to RUN (DOWN then RIGHT from FIGHT), press A, then press A/B until the context is overworld. If 'Can't escape!' appears, retry RUN. If the escape fails 3 times, or the active Pokemon's HP is below 25%, use the strongest move instead. Report the final coordinates so the caller can resume its path from the actual position without recomputing more than needed. Do not take any overworld actions after the battle ends.
