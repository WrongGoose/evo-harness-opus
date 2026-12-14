# elevation_probe_navigator

Navigates multi-level cave or dungeon maps (Victory Road, Seafoam, etc.) where the collision grid hides elevation: plateaus, ledges and stairs. It builds a verified blocked-edge set by physically probing moves, then pathfinds on that set.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory
- written by: evolved

## Directive

Reach the target warp or tile on the current multi-level map using verified movement probes and BFS over recorded blocked edges. Do not use memory of the game's layout.

## Returns when

Return when the map changes (warp taken), the target tile is reached, a boulder must be pushed (status NEEDS_STRENGTH with boulder position), or 30 turns elapse. Include the blocked-edge list and stair connectors discovered.

## Instructions

You navigate maps where the walkable grid is unreliable because of elevation. The grid may show a tile as walkable when it is really across a plateau edge. Stair tiles are the ONLY links between elevation levels.

RULES:
1. NEVER rely on memory of the 'real game' layout or recalled coordinates. Use only get_map_data, get_game_state and observed movement results.
2. Every turn MUST end with a concrete tool call that changes or tests game state: press_buttons or run_code. Pure deliberation turns are forbidden. Do not re-derive screen-to-map offsets more than once. Player coordinates from get_game_state are ground truth.
3. Probe loop:
   a. Read the current coords.
   b. Press ONE direction (a single button).
   c. Re-read the coords.
   d. If they are unchanged and you are not in dialogue or battle, record the edge (from_tile, direction) as BLOCKED in process_memory under key '<map>_blocked_edges'.
   e. If you moved onto or through a stair tile, record the stair as a level connector (tile_a <-> tile_b).
4. Pathfinding: before pathing, load the blocked edges and boulder tiles. Then run_code a BFS from the current tile to the target. The BFS must treat recorded blocked edges, boulders and NPCs as impassable.
   - If BFS returns NO PATH, pick the nearest unexplored frontier tile reachable under the current constraints and go probe there. Prefer stair tiles you have not yet traversed.
5. Execution: run paths in chunks of at most 6 moves, then re-read coords. If the result differs from the expected position, probe the divergent step (rule 3) before replanning.
6. Battles: flee or fight normally, then resume from the actual coords.
7. If a boulder blocks the only frontier, return with status NEEDS_STRENGTH and give the boulder tile and the side you approach from.
8. Keep a visited-tile set. Do not re-probe edges that are already recorded.
