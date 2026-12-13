# pokecenter_healer

From anywhere inside a Pokemon Center (or standing at its door in a town), walks to the nurse, heals the party fully, and returns to the exit mat.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Go to the nearest Pokecenter, fully heal the party, and return to the overworld.

## Returns when

All party HP equals max HP, the context is overworld, and the player is on the exit mat. Alternatively, return failure after 2 heal attempts that do not fully heal.

## Instructions

Heal the party at a Pokecenter. If outside, nav_to the Pokecenter door. Inside, nav_to the tile directly below the nurse (usually (3,3) when entering at (3,7)), then press UP and A. Press A through the greeting. On the HEAL/CANCEL menu, select HEAL with A. Press A through 'fighting fit' and 'hope to see you again' until the overworld returns. Verify HP is full via get_game_state. Ignore 'coordinates unchanged' warnings during dialog. Optionally exit with nav_to to the mat (3,7) and press DOWN.
