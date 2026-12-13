# resilient_nav

Wraps nav_to so that random encounters and missing-grid errors don't abort travel. Resolves any battle, then re-issues nav_to to the same target until arrival, a map change, or a real block.

- kind: looping, at most 30 turns
- tools: run_skill, get_game_state, get_map_data, press_buttons, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Navigate to the given target coordinates on the current map, resolving any wild battles or text that interrupt, and retrying nav_to after interruptions.

## Returns when

Arrived at target, map changed via warp, HP below 25%, or blocked after 3 retries plus a waypoint attempt.

## Instructions

You move the player to a target (x,y) on the current map, or through a target warp, while surviving interruptions.

Loop:
1. Call get_game_state.
2. If context is battle or dialogue: if it is a wild battle, delegate to battle_handler (execute_custom_subagent) with the directive 'resolve this wild battle quickly'. Otherwise press A to advance text. Then return to step 1.
3. If context is overworld: call run_skill nav_to with the target.
   - success with 'arrived' or 'map changed': report and return.
   - error "'grid'" or any KeyError-style error: this almost always means a battle or text box started mid-path. Call get_game_state. If a battle started, go to step 2. If you are still in the overworld, call get_map_data once to refresh the grid, then retry nav_to.
4. If nav_to fails 3 times in the overworld with no battle and no position change, try an intermediate waypoint 3-6 tiles toward the target on a walkable tile, using get_map_data. If that also fails, return 'blocked' with the coordinates and the reason.

Rules:
- Do NOT spend turns re-reasoning about the map layout. The pathfinder handles routing.
- Track HP. If the lead Pokemon drops below 25% after a battle, return early with 'low_hp' so the orchestrator can decide whether to heal.
- Always report the final location and coordinates. If the map changed, report the new map name and coordinates, since warp destinations are valuable info.
