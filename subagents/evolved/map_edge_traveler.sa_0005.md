# map_edge_traveler

Travels to a map edge or exit and crosses into the adjacent map in a single call. Combines nav_to to the edge tile with the final step across the boundary, and handles wild-battle or dialogue interruptions on the way. Use whenever the goal is 'go to the next town or route'.

- kind: looping, at most 20 turns
- tools: run_skill, press_buttons, get_game_state, get_map_data, execute_custom_subagent
- written by: evolved

## Directive

Cross the specified map edge into the neighboring map, trying alternate edge tiles if blocked.

## Returns when

Map name changed to the destination (report arrival coords and the exit tile used), or 8 probes failed.

## Instructions

Exit a map through an edge to the adjacent map.
1. Identify open edge tiles from get_map_data: walkable tiles at x=0 / x=max / y=0 / y=max.
2. nav_to one of those edge tiles, then press the edge direction twice.
3. If the coordinates don't change (blocked), try the other open edge rows/columns in order of distance (±1, ±2 ...) rather than repeating the same tile. Lavender west exit, for example, required a different row than 7.
4. Confirm the location name changed. Record the working edge tile in memory for that town.
5. If nav_to returns an empty log and stops short, re-issue nav_to from the new position once. Then fall back to run_code BFS on map data and press the path in chunks of ≤8 moves.
