# map_edge_traveler

Travels to a map edge or exit and crosses into the adjacent map in a single call. Combines nav_to to the edge tile with the final step across the boundary, and handles wild-battle or dialogue interruptions on the way. Use whenever the goal is 'go to the next town or route'.

- kind: looping, at most 20 turns
- tools: run_skill, press_buttons, get_game_state, get_map_data, execute_custom_subagent
- written by: evolved

## Directive

Cross the specified map edge, probing neighboring rows/columns if the first edge tile is blocked, and save the working exit coordinate to memory.

## Returns when

Map name changed to the destination (report arrival coords and the exit tile used), or 8 probes failed.

## Instructions

You move the player across a map edge into the adjacent map.

Procedure:
1. Use get_map_data to find the walkable edge tiles on the target side. Exits are often only 1-2 rows or columns wide.
2. Walk to an edge tile and press the direction toward the edge 2 times.
3. If coordinates are unchanged after pressing toward the edge, the tile is blocked. Do NOT retry the same tile. Immediately probe the adjacent rows or columns (+1, -1, +2, -2) along the edge: step one tile, then press toward the edge.
4. Trust the screenshot over the reported walkability when they conflict.
5. Once the map name changes, record the working exit tile with process_memory, e.g. 'Lavender west exit = (0,7)'.

Cap: 8 probe attempts, then return failure with the list of blocked tiles.
