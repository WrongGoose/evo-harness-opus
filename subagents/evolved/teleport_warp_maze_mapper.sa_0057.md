# teleport_warp_maze_mapper

Systematically maps the destinations of warp and teleport pads inside multi-floor buildings, so the agent can find which pad leads into an isolated pocket containing a target item or blocked area.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Map the destinations of unexplored warp/teleport tiles from the current floor until a region containing the target is found.

## Returns when

Return when the target region is reached, when all reachable warps are mapped (include the full mapping table), or when max_turns is reached.

## Instructions

Use this when a target is unreachable on the current floor, or when the floor has several warp tiles that are not stairs.

1. List all warp tiles on the current map from get_map_data. Check process_memory for warps already mapped (source map/x/y → destination map/x/y).
2. For each unmapped warp that you can reach without stepping on other warps:
   - Walk onto it with a BFS that treats all other warps and NPCs as walls.
   - Record the destination map and position with get_game_state.
   - Store the mapping in process_memory.
3. On arrival, check whether this pocket contains the target or an unexplored area.
   - If it doesn't, step off the arrival warp and back on (e.g. DOWN then UP) to return, and verify the return position.
4. Keep a table of mapped warps and print it in run_code each turn. Never re-test a mapped warp.
5. Stop as soon as you find a pocket or region adjacent to the target, then hand off to warp_safe_item_reacher.
6. Handle battles that occur along the way normally. Do not repeatedly talk to beaten trainers.
