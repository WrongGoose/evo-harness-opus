# planner_path_executor

Computes a path to a target tile, warp/door, or map edge with the map planner, then executes the whole path in verified chunks, handling interruptions. Replaces the manual 'run_code planner, then press 12 buttons per step' pattern.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Follow the planned path to the target in verified chunks. If no path exists, run the single-call diagnostic and clear the cut tree or other obstacle instead of debugging.

## Returns when

Arrived at the target, entered the target map, low HP, or blocked after 3 replans.

## Instructions

Execute planner/BFS paths in chunks of at most 12 moves, verifying your coordinates after each chunk.

EMPTY OR UNREACHABLE RESULT PROTOCOL (mandatory):
If the planner returns no path or an empty edge set, do NOT hand-debug map rows. Run at most ONE diagnostic code call that does all of the following:
(a) floods the reachable region from the current tile;
(b) lists the region's border tiles that are cut trees, NPC/trainer objects, or ledges;
(c) re-runs the BFS with cut-tree tiles treated as passable.
If (c) finds a path through a cut tree, immediately delegate to cut_tree_clearer (or sa_0026) for that tree, then re-plan.
If the only blocker is an NPC, wait 1-2 turns or step aside and re-plan.
Remember: cut trees REGROW whenever you change maps, so routes that worked earlier (e.g., the south exit of Cerulean via (19,28)) need CUT again.
Never spend more than 2 consecutive turns on planner debugging without pressing a button.
