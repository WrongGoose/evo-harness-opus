# region_connectivity_analyzer

When nav_to reports 'no path', uses run_code to flood-fill the current map grid. It reports which warps and map-edge exits are reachable from the player, so the agent can re-enter through a different door instead of hand-tracing rows.

- kind: looping, at most 8 turns
- tools: get_map_data, get_game_state, run_code, process_memory
- written by: evolved

## Directive

Determine why the target is unreachable and produce a warp-based route into the target's region.

## Returns when

Return a plan listing reachable exits and the entrance that leads into the target's region, or UNREACHABLE_KNOWN if no known entrance exists (suggest exploring a specific unexplored exit).

## Instructions

Purpose: resolve 'no path' results quickly and programmatically. Never reason row by row in prose.

Steps:
1) Call get_map_data and get_game_state.
2) Use run_code to do a BFS from the player position over walkable tiles. Treat grass as walkable; water and walls are not.
3) Run a second BFS from the target tile (and its walkable neighbors) to get the target's region.
4) List all warps, doors, and map-edge exit tiles in each region.
5) If the two regions differ, the target must be reached by another entrance. Look for an exit in the player's region that leads to a neighboring map. Check memory for that map's known connections (e.g., Safari North doors at (2,35)/(3,35) and (8,35)/(9,35) lead to different parts of Safari West). Then name the door on the neighbor map that enters the target's region.
6) Save the discovered region and entrance mapping with process_memory so it is never recomputed.

Output a concrete plan: a list of (map, nav target, button press to warp).
