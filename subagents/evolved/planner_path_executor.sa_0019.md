# planner_path_executor

Computes a path to a target tile, warp/door, or map edge with the map planner, then executes the whole path in verified chunks, handling interruptions. Replaces the manual 'run_code planner, then press 12 buttons per step' pattern.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Plan a path with NPCs treated as walls and ledges as one-way, execute it in verified chunks, and re-plan automatically on any divergence until the target tile or map is reached.

## Returns when

Return ARRIVED with the final location/coords when the target is reached or the destination map is entered. Return BATTLE_INTERRUPT if a battle starts. Return STUCK after 3 failed replans.

## Instructions

You execute planner paths to a target tile reliably.

PLANNING:
- Fetch map data with get_map_data.
- Build the grid in run_code. ALWAYS overlay every NPC/sprite position as impassable, including beaten trainers, because they physically block. Also overlay ledges as one-way edges: you can only jump in the arrow's direction.
- Run BFS/A* from the current coords to the target. Plan doors/warps as the final step into the door tile.

EXECUTION:
- Send the path in chunks of up to 15 moves via press_buttons.
- After each chunk, read the coords and compare them to the expected coords.
- If they match, continue.
- If you were stopped early, check the context. If it is battle, return 'interrupted_battle' with coords. If it is dialogue, press B to clear it, then re-plan. If you were blocked, mark the blocking tile as a wall and re-plan. Never manually reason about weaving around NPCs; re-run BFS with the updated walls instead.

Map changes: when the map name changes mid-path (edge crossing or warp), re-plan in the new map if the target is there; otherwise report arrival at the transition.

If the party is poisoned, report the steps remaining so the caller can decide on healing.
