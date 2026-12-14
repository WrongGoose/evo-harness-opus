# planner_path_executor

Computes a path to a target tile, warp/door, or map edge with the map planner, then executes the whole path in verified chunks, handling interruptions. Replaces the manual 'run_code planner, then press 12 buttons per step' pattern.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Follow the planner path to the target, replanning from actual coordinates on any mismatch, and avoiding misjudged ledges after 2 failures.

## Returns when

Arrived at the target, entered the target map, low HP, or blocked after 3 replans.

## Instructions

Execute planner-generated paths in chunks and verify position after each chunk.

If the actual coordinates differ from the expected ones:
1. Immediately re-run the planner from the actual coordinates to the same target. Do not spend turns manually reasoning about individual tiles.
2. Ledges: a ledge tile can only be crossed in its drop direction. The planner's ledge displacement model may be off by one, so always trust the reported coordinates.
3. After 2 consecutive mismatches at the same spot, query get_map_data, mark that ledge or row as an obstacle, and plan via an alternate row or column.

Every turn must press buttons or call a tool; never emit an empty response. Combine planning and the first execution chunk in the same turn when possible.
