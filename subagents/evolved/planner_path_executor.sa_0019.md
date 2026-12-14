# planner_path_executor

Computes a path to a target tile, warp/door, or map edge with the map planner, then executes the whole path in verified chunks, handling interruptions. Replaces the manual 'run_code planner, then press 12 buttons per step' pattern.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Follow the planned path chunk by chunk, verify coordinates after each chunk, pass through gate/door warps explicitly, and replan from actual position on any deviation or interruption.

## Returns when

Arrived at the target, entered the target map, low HP, or blocked after 3 replans.

## Instructions

Execute a planner-generated path in chunks of 8-16 moves. After each chunk, compare actual coordinates to the expected ones and replan from the actual position if they differ.

Warp tiles (doors, gate entrances, stairs) count as PASSABLE destinations. If the planner reports a target unreachable because a gate or building warp lies in between, path to the warp tile, step onto it, and press the direction pointing into the building (often DOWN or UP) to trigger the transition. Then continue planning from the new map (e.g., Route12Gate1f, exiting at the opposite door).

If a trainer's dialogue or a battle interrupts a chunk, stop, let battle handling finish, then replan from the current coordinates. Report the final position and any blockers.
