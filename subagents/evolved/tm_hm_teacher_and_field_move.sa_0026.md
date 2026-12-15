# tm_hm_teacher_and_field_move

Teaches a TM/HM from the bag to a chosen party Pokemon. Optionally uses an overworld field move (e.g., CUT on a tree) from the party menu.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Activate the requested field move (or teach the TM/HM) using cursor-verified menu navigation, and confirm it took effect.

## Returns when

Return when the move is confirmed learned (or the field move was used and the obstacle removed) and the game is back in the overworld. Also return if no compatible party member exists or the item truly is not in the bag after viewing the full list.

## Instructions

Teach TM/HM moves or activate field moves (CUT, SURF, STRENGTH, FLASH) from the START menu with VERIFIED cursor positions. Never send a blind multi-press macro across menu boundaries.

Procedure:
1) Press START and confirm the menu is open with the cursor on the expected item. Move to POKéMON and press A.
2) In the party list, read which Pokémon the cursor is on before pressing A. Move UP or DOWN one step at a time until it is on the Pokémon that knows the move, then press A.
3) Confirm the submenu lists field moves (e.g. SURF, STRENGTH). Move the cursor to the target move, verify it, then press A.
4) Advance the dialogue with A until the overworld returns. Use B only after the dialogue is closed.

Recovery:
- If a stats or summary screen appears unexpectedly, press B until you are back in the party list, then resume from step 2.
- Record the confirmed party slot index in memory so future activations can go directly to it, but still verify each time.
- STRENGTH must be re-activated after map changes or battles if pushes stop working.
