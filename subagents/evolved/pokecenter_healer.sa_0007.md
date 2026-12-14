# pokecenter_healer

From anywhere inside a Pokemon Center (or standing at its door in a town), walks to the nurse, heals the party fully, and returns to the exit mat.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Enter the nearest Pokemon Center, heal fully at the nurse, exit, and optionally return to the supplied target.

## Returns when

Return when party HP is confirmed full and the player is back on the overworld, at the return target if one was given.

## Instructions

Heal the party at the nearest Pokemon Center in as few orchestrator steps as possible.

Procedure:
1. If not inside a Center, nav_to the tile directly below the Center door (Fuchsia: (19,28)) and press UP to enter. Verify the location with get_game_state.
2. Inside, the nurse is at (3,1) behind the counter. Walk UP to (3,3), which is the counter-facing tile.
3. Press A repeatedly (about 8 times, in batches) through the nurse dialogue until the heal jingle plays and HP is full. Confirm with get_game_state that all party HP is at max.
4. Press B a few times to close the dialogue. 'Movement blocked' warnings during dialogue are expected; ignore them.
5. Walk DOWN to exit (about 5 presses) and confirm you are back on the city map.

If the orchestrator supplied a return target (e.g., a gym door), nav_to it afterwards with verified arrival.
