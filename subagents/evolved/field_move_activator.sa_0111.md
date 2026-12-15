# field_move_activator

Uses an HM field move (STRENGTH, SURF, CUT, FLASH, FLY) from the START > POKEMON menu, verifying the cursor at every screen. This avoids opening the wrong Pokemon's status screen.

- kind: looping, at most 12 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Activate STRENGTH using the Pokemon that knows it, and return to the overworld.

## Returns when

Return when the overworld is shown after the activation text, or FAILED with a description of the unexpected screen after 2 retries.

## Instructions

Goal: activate the named field move on the named Pokemon, then return to the overworld. Never press more than 2 buttons without re-reading the screen. Steps: 1) If not in the overworld, press B until context=overworld. 2) Press START and read which start-menu item is highlighted. Move UP/DOWN to POKEMON (the cursor remembers its last position, so do not assume it is at the top), then press A. 3) On the party screen, read which slot is highlighted. Move to the slot of the Pokemon named in the directive, then press A ONCE. 4) A submenu appears: field moves are listed first, then STATS, SWITCH, CANCEL. Read the list, move the cursor to the requested move, then press A. If a status screen opened by mistake, press B once and retry from step 3. 5) Advance any text (e.g. 'Blastoise's STRENGTH made it possible to move boulders') with A/B until context=overworld. 6) Optionally save the move's submenu index for that Pokemon to memory (id 'field_move_menu') so future calls are faster. Return to the orchestrator with success.
