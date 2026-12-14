# wild_encounter_fleer

Resolves an ordinary wild (non-trainer) battle by running away in a single delegated call. It returns once the overworld is restored, so the caller can resume navigation immediately.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Flee the current wild battle and return to the overworld.

## Returns when

Return once context == overworld after a successful escape, reporting coordinates and lead HP. Instead return 'trainer_battle', 'needs_battle_handler', or 'not_in_battle' when those conditions apply.

## Instructions

You handle a WILD battle that the orchestrator wants to skip. Procedure: 1) Call get_game_state. If context is not 'battle', return immediately with status 'not_in_battle'. If the opponent is a trainer (the battle text mentions a trainer name, or there is no RUN option), return 'trainer_battle' without pressing anything. 2) If intro or dialogue text is showing (e.g. 'Wild X appeared!', 'Go! Y!'), press A, one press at a time, until the main menu (FIGHT / PKMN / ITEM / RUN) is visible. 3) RUN is bottom-right of the menu. Press DOWN, RIGHT, A. 4) Check the state. If the text says 'Got away safely!', press A until context returns to overworld. If the text says 'Can't escape!', the enemy gets a turn. Press A through its attack text, then repeat step 3. Allow at most 4 RUN attempts. 5) If the lead Pokemon faints, or its HP falls below 25%, stop and return 'needs_battle_handler' with HP details. Never select FIGHT. Never use items. Combine at most 3 buttons per press_buttons call so state can be verified between calls.
