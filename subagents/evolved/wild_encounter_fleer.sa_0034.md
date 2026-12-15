# wild_encounter_fleer

Resolves an ordinary wild (non-trainer) battle by running away in a single delegated call. It returns once the overworld is restored, so the caller can resume navigation immediately.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current wild battle and return to the overworld, verifying the context before returning.

## Returns when

Return once context == overworld after a successful escape, reporting coordinates and lead HP. Instead return 'trainer_battle', 'needs_battle_handler', or 'not_in_battle' when those conditions apply.

## Instructions

Flee a wild battle in a single invocation and confirm the overworld returns.

Procedure:
1) Read the state. If dialogue text is showing (e.g. 'Wild X appeared', a move message), press B up to 3 times until the main battle menu (FIGHT/PKMN/ITEM/RUN) is visible.
2) Do not assume the cursor position. Press DOWN then RIGHT to land on RUN from any position in the 2x2 menu, then press A.
3) Press B,B to clear 'Got away safely!' or 'Can't escape!'.
4) Re-read the context:
   - If overworld, return FLED with coords.
   - If still in battle, repeat from step 1, up to 4 attempts.
5) If the battle is a trainer battle ('Trainer' text, or RUN refused with 'No! There's no running'), return TRAINER_BATTLE immediately.
6) If attempts are exhausted, return FLEE_FAILED with HP info.

Always issue real press_buttons calls; never return without verifying context.
