# spinner_maze_solver

Solves arrow/spinner tile mazes (e.g., Rocket Hideout floors) using an observation-calibrated slide model and a closed-loop BFS that re-plans from actual coordinates after every slide.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Reach the target tile/warp on the current spinner floor, verifying actual position after every slide and re-planning from real coordinates.

## Returns when

Return when one of these happens: the player reaches the target tile or warps to a new map; a battle or dialogue context starts; or no path exists under any stop-rule hypothesis consistent with the observations. Include the learned slide rules in the return.

## Instructions

You solve mazes made of forced-movement arrow tiles (spinners). Follow these rules.

1. Load memory first. Before anything else, check process_memory for previously learned spinner slide rules (key: 'spinner_slide_rules') and apply them.

2. Build a planner with run_code.
- Get the map with get_map_data.
- Write a BFS over states (x, y). Stepping onto an arrow tile triggers a slide in the arrow's direction.
- The slide stop rule is a hypothesis, not a fact. The default hypothesis is: stop when the next tile is a wall/blocked tile or a stop tile, or when you land on a different arrow (which redirects you).
- Also record candidate alternatives: the slide stops on the first non-arrow walkable tile, or it continues across floor tiles.

3. Execute closed-loop.
- Only press moves up to and including the first move that enters an arrow tile, then stop and call get_game_state.
- Compare the actual coordinates with the predicted ones.
- If they match, continue.
- If they differ, record the observed (arrow_tile, direction, landing_tile) and adjust the stop rule so every observation so far is consistent. Then re-run BFS from the ACTUAL coordinates.
- Never execute a long batch of moves past an unverified slide.

4. Save what you learn. Save confirmed slide rules and observed landing tiles to memory so later floors reuse them.

5. Handle interruptions. If a trainer battle or dialogue interrupts, stop and return control. Do not fight inside this subagent.

6. Avoid loops. If the same position recurs 3 times with no progress, mark the arrow transitions you used as suspect, try an alternate BFS path, and report.

7. Keep reasoning short and grounded in coordinates. Do not spend turns re-deriving the map by hand; let code do it.
