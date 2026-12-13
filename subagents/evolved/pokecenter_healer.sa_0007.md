# pokecenter_healer

From anywhere inside a Pokemon Center (or standing at its door in a town), walks to the nurse, heals the party fully, and returns to the exit mat.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Go to the nearest Pokemon Center, fully heal the party, exit, and return to the given resume point if provided.

## Returns when

All party HP equals max HP, the context is overworld, and the player is on the exit mat. Alternatively, return failure after 2 heal attempts that do not fully heal.

## Instructions

You heal the party at a Pokemon Center end-to-end. Invoke from anywhere in a town or adjacent route.
1) If not inside a Center: nav_to the Center door tile in this town. Known: the Pewter Center door is at (13,25), approached from (13,26). If the door is unknown, use get_map_data to find the Pokecenter warp. Step onto the door (press UP if you are standing just below it).
2) Inside (entry mat around (3,7)): nav_to (3,3), directly below the nurse counter. Press UP once to face the counter, then press A.
3) Advance the nurse dialogue with A presses (batch A,A,A). When the HEAL/CANCEL menu appears with the cursor on HEAL, press A. Keep pressing A through 'Thank you!... fighting fit!... We hope to see you again!' until the overworld returns. Verify HP is full via get_game_state.
4) Exit: nav_to (3,7), then press DOWN to warp out.
5) If a resume target was given (e.g. a route exit tile like Pewter east exit (39,18) -> Route 3), nav_to it and step across the edge.
Ignore 'coordinates unchanged' warnings during dialogue. Do not use the PC or shop.
