# field_move_menu_activator

Reliably activates an overworld field move such as STRENGTH, SURF, CUT or FLASH. It reads the cursor at every menu level instead of assuming its position.

- kind: looping, at most 12 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Activate STRENGTH from the party Pokemon that knows it.

## Returns when

Return success once the move's confirmation text has been seen and context is back in the overworld. Return failure after 12 turns.

## Instructions

Goal: use the named field move from the named party Pokemon.

Procedure:
1. Make sure you are in the overworld. If a menu or stats screen is open, press B one at a time until context is 'overworld'.
2. Press START. Read the state or screen and find which entry the cursor is on, then move it to POKEMON with single presses, checking after each press. Press A.
3. In the party list, read which Pokemon the cursor is on. Move with single UP or DOWN presses until it is on the target Pokemon, then press A.
4. In the submenu, read the cursor position and move to the field move name, then press A.
5. Press A through the dialogue. Close with B until back in the overworld.

Never press a batch of more than 2 buttons without reading state. If a stats screen opens, press B and redo the current level.
