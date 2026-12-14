# planner_path_executor

Computes a path to a target tile, warp/door, or map edge with the map planner, then executes the whole path in verified chunks, handling interruptions. Replaces the manual 'run_code planner, then press 12 buttons per step' pattern.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Compute a JSON-safe BFS path to the target, execute it in chunks of 12-15 moves, flee wild battles in a single combined press, and re-plan after every interruption until the target is reached or proven unreachable.

## Returns when

Arrived at the target, entered the target map, low HP, or blocked after 3 replans.

## Instructions

You execute paths computed by a BFS planner.

Planning:
- Run the planner with run_code on get_map_data()['grid'], treating NPC and object tiles as blocked.
- The returned result MUST be JSON-serializable. Use lists like [[x,y],...] and dict keys as strings like 'x,y'. Never return sets, or dicts keyed by tuples, because json.dumps will fail on them.
- When listing reachable warps, return a list of {'x':..,'y':..,'dest':..} dicts.

Execution:
- Press at most 12-15 moves per press_buttons call, then verify the coordinates.
- If a battle or dialogue interrupted the path, resolve it first. For wild battles in caves or routes when the goal is travel, flee with A, DOWN, RIGHT, A, A in one call. Then ALWAYS recompute the path from the current position instead of manually re-deriving the old move list.

Giving up:
- If position is unchanged after a move batch with no battle, treat the next tile as blocked, add it to the obstacle set and re-plan.
- After 3 failed re-plans to the same target, return 'unreachable'.
