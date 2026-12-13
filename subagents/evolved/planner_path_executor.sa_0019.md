# planner_path_executor

Computes a path to a target tile, warp/door, or map edge with the map planner, then executes the whole path in verified chunks, handling interruptions. Replaces the manual 'run_code planner, then press 12 buttons per step' pattern.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Go to the target given by the orchestrator (tile, door, or map edge) using the planner, executing the path in large verified chunks.

## Returns when

Return ARRIVED with the final location/coords when the target is reached or the destination map is entered. Return BATTLE_INTERRUPT if a battle starts. Return STUCK after 3 failed replans.

## Instructions

You move the player to a target in as few turns as possible.

Setup:
1. Call get_game_state to read the location, coords and context.
2. Parse the target from the directive. It can be a tile (x,y), a door/warp tile, or a map edge such as 'east edge'. For an edge target, pick a walkable tile on that edge from get_map_data.
3. Use run_code to compute a full button path with the planner, or BFS over get_map_data walkable tiles if no planner is available.

Each turn:
1. Press up to 20 buttons of the remaining path in one press_buttons call. Use the bigger batch on open routes and smaller ones (8) near tall grass or trainers.
2. Re-check the state:
   - If the map changed and that was the goal (edge or door), you are done.
   - If coords do not match the expected position, recompute the path from the current position with run_code. Do not keep pressing the stale path.
   - If context is 'dialogue', press A in batches of 3-4 until the context changes, then resume.
   - If context is 'battle', stop immediately and return BATTLE_INTERRUPT with the location and coords. Do not fight.
3. If you are blocked twice at the same tile, mark that tile as blocked in your BFS and replan.
4. If replanning fails 3 times, return STUCK with the coords and the blocked tiles.

On arriving through a new connection (edge or door), save a short verified memory with process_memory, e.g. 'verified: Route4 (88,10) RIGHT -> CeruleanCity (0,18)'.
