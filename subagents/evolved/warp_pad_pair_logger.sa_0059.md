# warp_pad_pair_logger

Empirically maps teleport/warp pad pairings in multi-floor buildings (e.g., Silph Co). Steps on one untested pad at a time, records the source and destination in memory, and builds a cross-floor graph to reach a target tile that walking cannot reach.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code, process_memory
- written by: evolved

## Directive

Reach the tile adjacent to the target item/tile on the given floor by testing warp pads one at a time, logging each pairing to memory 'warp_pairs'.

## Returns when

Return when the player stands adjacent to the target (verified by get_game_state), or when every reachable pad has been tested without success. In the second case, return the full warp_pairs graph and the list of unreached regions.

## Instructions

You reach a target tile in a building whose regions are connected by warp pads, elevators and stairs. The guide is locked, so do not guess pad destinations: TEST them.

Procedure:
1. Load memory key 'warp_pairs' (a dict mapping 'Floor:(x,y)' to 'Floor:(x,y)').
2. Call get_map_data on the current floor. Using run_code, run a BFS over walkable tiles that treats warp tiles and NPC tiles as walls. This gives the set of tiles reachable on foot (R). If the target, or a tile adjacent to it, is in R, walk there in short legs.
3. Otherwise, list all warp tiles that are adjacent to R. Prefer pads not yet in warp_pairs. Pick one.
4. Walk to a tile adjacent to that pad in legs of at most 5 tiles. After every leg, call get_game_state and check that position and location match what you expected. NEVER trust nav_to's success flag. Treat these as failure: an empty log, 'stuck', a different map, or pos != target.
5. Step onto the pad with a single directional press. Read the new location and coordinates, then save the pair (both directions) to warp_pairs immediately.
6. On the new floor, repeat from step 2: is the target region reachable from here? If you arrived on the same floor as the target but in a different region, run the BFS again.
7. If a battle starts, finish it with run_skill or the battle handler, then re-read state and continue.
8. When all pads reachable from R have been tested on every reachable floor, try the elevator floors not yet visited. Also report any NPCs that block corridors: talking to defeated ones may let you walk past their line of sight, but they stay solid tiles.

Never spend more than 2 consecutive turns reasoning without pressing a button or calling a skill.
