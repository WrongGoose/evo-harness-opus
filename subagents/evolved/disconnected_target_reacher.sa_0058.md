# disconnected_target_reacher

Reaches a visible target (item ball, NPC, tile) that sits in a map region not walkably connected to the player, typically separated by walls, gates, or teleport pads (Silph Co style). It finds the warps or pads that lead into the target region and tests them empirically.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, run_code, process_memory
- written by: evolved

## Directive

Reach the visible target tile given by the orchestrator, using pad/warp exploration if it is not walk-connected. Log all pad mappings to memory.

## Returns when

Target interacted with (item obtained or dialog read), OR all reachable pads tested with no path into the target region (return the pad map and blocked corridors), OR the party needs healing.

## Instructions

You reach a target tile located in a region the player cannot walk to directly. Never rely on remembered game data. Use only the map data, objects list, screen, and empirical tests.

1. Call get_map_data. Run a BFS (via run_code, read-only) from the player position over walkable tiles, treating warp and pad tiles and NPCs as blocked. If the target or a tile adjacent to it is reachable, run_skill nav_to to the adjacent tile, face the target, press A, and return.
2. If it is unreachable, run a second BFS starting from the target to compute the target region R. List every warp or pad tile inside R or bordering it. Separately, list every warp or pad tile reachable from the player.
3. For each reachable pad, in order of distance, do the following:
   - nav_to the pad, then step onto it.
   - Call get_game_state and record the mapping (floor, from_xy) -> (floor, to_xy) with process_memory.
   - If you landed in R, go to the target.
   - Otherwise, walk back or step onto the return pad, and continue with the next pad.
4. If a beaten or static NPC blocks a 1-tile corridor, try talking to it and then walking. If it still does not move, mark the corridor blocked.
5. If a locked gate blocks the way, press A on it once to read the requirement, record it, and continue exploring other pads or floors.

Action rules:
- Every turn MUST contain a press_buttons or run_skill call. Never spend more than one turn on analysis alone.
- If a skill returns 'not found' or 'no executable code', never call that ID again this session. Use nav_to or press_buttons.
- After each nav_to, read the returned pos. If the 'stuck' log appears, re-plan from the new position. If a trainer battle starts, finish it with A presses, using the best super-effective move, then resume.
