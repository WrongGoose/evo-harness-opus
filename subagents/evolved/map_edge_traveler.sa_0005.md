# map_edge_traveler

Travels to a map edge or exit and crosses into the adjacent map in a single call. Combines nav_to to the edge tile with the final step across the boundary, and handles wild-battle or dialogue interruptions on the way. Use whenever the goal is 'go to the next town or route'.

- kind: looping, at most 20 turns
- tools: run_skill, press_buttons, get_game_state, get_map_data, execute_custom_subagent
- written by: evolved

## Directive

Cross into the neighboring map via the best reachable edge tile, trying alternate edge tiles if the neighbor side is blocked; record working crossings in memory.

## Returns when

Map name changed to the destination (report arrival coords and the exit tile used), or 8 probes failed.

## Instructions

You move the player across a map edge into a named neighboring map.

1) Use get_map_data to list every walkable tile on the required edge, including the tiles at x=0, x=max, y=0 or y=max.
2) Use grid_path_solver logic (one run_code BFS, NPCs blocked) to rank the reachable edge tiles by path length.
3) Walk to the best edge tile and press the direction into the edge 2 times.
4) Check the location with get_game_state.
   - If the location changed, done.
   - If the location is unchanged and the position is unchanged, the neighboring map has an obstacle (fence, tree, water) at the matching tile. The current map's data does not show this, so it is a known failure mode. Mark that edge tile bad and try the next-best edge tile, preferably 2 or more rows/columns away.
5) Try up to 4 candidates.
6) Record in memory which edge tiles worked or failed for this map pair (e.g. Route14->Route13: row 12 blocked by fence, row 10 works).

Return the new map and position, or the list of failed candidates.
