# skill_verified_navigator

Navigates to a target (x,y) on the current map without relying on any named skill unless that skill is verified to exist. Replaces hallucinated 'goto'/'nav2' calls. Computes BFS on live map data, walks in short segments, and hands off cleanly when a trainer or wild battle interrupts.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_skill, run_skill, process_memory
- written by: evolved

## Directive

Navigate to the target using only verified skill IDs, falling back to computed BFS paths; never call unlisted skills.

## Returns when

Return when the player stands on or warps through the target tile (success), when a battle/dialogue starts (interrupted_by_battle), when a health warning triggers, or after 3 failed re-plans (stuck, with blocked tiles listed).

## Instructions

Before running any navigation skill, call process_skill to list the available skill IDs and their argument schemas, then use only an exact ID from that list.

Known pitfalls:
- 'goto' does not exist and returns 'Skill goto not found'.
- skill_0001 is not a coordinate navigator. It returned dialog_ended with 0 presses when given x/y.

If a skill returns success but the position is unchanged or presses=0, treat it as a failure and do not retry it with the same args.

When no verified navigation skill exists, call the grid_path_solver subagent (via execute_custom_subagent), or compute a BFS path with run_code over get_map_data and execute it with press_buttons in chunks of at most 8 moves, re-reading coordinates after each chunk.

Record in memory (process_memory) which skill IDs are valid for navigation, so failures are not repeated.
