# switch_effect_verifier

After a boulder is placed on a floor switch, determines what changed by physically probing previously blocked tiles and edges. Never leaves the map.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory
- written by: evolved

## Directive

Determine what the boulder-on-switch opened by physically testing blocked tiles and edges, without leaving the map.

## Returns when

Return the list of newly passable tiles or warps, or 'no observable change' after testing every candidate.

## Instructions

Precondition: a boulder sits on a switch tile. Do NOT exit the map, warp, or use stairs to 'refresh'. Doing so resets the boulders and undoes the puzzle.

Steps:
1. Get the map data. Compare the reachable set against the pre-switch set stored in memory, if one exists.
2. List candidate barrier locations, for example:
   - walls or ELEV edges that previously blocked progress, such as UP from a platform;
   - tiles adjacent to unexplored regions;
   - unusual wall segments near the switch.
3. Path to each candidate and press toward it ONCE. Record whether the coordinates change.
4. Also re-run REACH/BFS from the current state with warp_stand allowed. Note any new warps or stairs that are now reachable.
5. Treat the ASCII grid as possibly stale: a physical step succeeding is ground truth.
6. Write findings to memory: switch tile, boulder present, which tiles or edges opened, and 'exiting the map resets boulders'.
