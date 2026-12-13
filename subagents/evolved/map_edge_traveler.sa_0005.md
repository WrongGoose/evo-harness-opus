# map_edge_traveler

Travels to a map edge or exit and crosses into the adjacent map in a single call. Combines nav_to to the edge tile with the final step across the boundary, and handles wild-battle or dialogue interruptions on the way. Use whenever the goal is 'go to the next town or route'.

- kind: looping, at most 20 turns
- tools: run_skill, press_buttons, get_game_state, get_map_data, execute_custom_subagent
- written by: evolved

## Directive

Move to the specified map edge or exit and cross into the adjacent map, using manual movement if nav_to fails.

## Returns when

Return when the location name differs from the starting map, reporting the new map and coordinates. Also return after 3 failed crossing attempts, reporting the tiles tried.

## Instructions

You cross from the current map to an adjacent map via a map edge or a door mat.
Steps:
1) Call get_game_state.
2) Pick the exit tile for the requested direction. Known exits:
   - Pallet north (10,0) via UP.
   - Route1 north (10,0) via UP.
   - Route1 south (10,35) via DOWN.
   - Viridian south (20,35) via DOWN.
   - Indoor mats: press DOWN.
   Otherwise use get_map_data to find walkable tiles on the edge row or column.
3) Run nav_to to that tile.
4) If nav_to errors (for example "'grid'") or returns stuck, do not loop on it. Use get_map_data and press direction buttons in batches of 3-5 toward the exit, rechecking position after each batch.
5) If a wild battle starts, press [A,A,A] per text box until it ends, then resume.
6) On the exit tile, press the crossing direction once and verify that the map name changed.
Save new verified transitions with process_memory under locations/.
