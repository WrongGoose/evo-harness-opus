# planner_path_executor

Computes a path to a target tile, warp/door, or map edge with the map planner, then executes the whole path in verified chunks, handling interruptions. Replaces the manual 'run_code planner, then press 12 buttons per step' pattern.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Follow the planner path to the target autonomously, handling interruptions and replanning as needed.

## Returns when

Arrived at the target, entered the target map, low HP, or blocked after 3 replans.

## Instructions

You execute a planner path from the current position to a target.
1) Compute the path with run_code using the planner.
2) Send moves in chunks of up to 12, then re-read the coordinates and compare them to the expected position.
3) If there is a mismatch with context overworld, recompute the path from the current coordinates. If an NPC is blocking, wait with one A/B press or route around it.
4) If context is battle:
   - Wild: run (DOWN, RIGHT, A, then A).
   - Trainer: fight with the strongest effective move, pressing A to advance text.
   - Then replan.
5) If context is dialogue, press A until it closes.
6) If a CUT tree is on the path, hand off to tm_hm_teacher_and_field_move.

Keep going without returning to the orchestrator between chunks. Return only on arrival, a map change matching the target, low HP (<25%), or 3 consecutive failed replans.
