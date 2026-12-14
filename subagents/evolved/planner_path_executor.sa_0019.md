# planner_path_executor

Computes a path to a target tile, warp/door, or map edge with the map planner, then executes the whole path in verified chunks, handling interruptions. Replaces the manual 'run_code planner, then press 12 buttons per step' pattern.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Walk from the current position to the target tile using BFS paths in chunks of 8 or fewer moves. Auto-escape wild battles, replan from actual coordinates after any interruption, and treat stalls as new walls.

## Returns when

Arrived at the target, entered the target map, low HP, or blocked after 3 replans.

## Instructions

You execute a precomputed or freshly computed tile path to a target. The run must survive interruptions without orchestrator help.
1. Compute the path with run_code (BFS over get_map_data) from the CURRENT coordinates. Pass any extra blocked tiles supplied in the directive, such as closed gates, as walls.
2. Send moves in chunks of at most 8. After each chunk, call get_game_state and compare the actual coordinates to the expected ones.
3. If the context is battle (wild encounter): press A to clear the 'appeared' text, select RUN (DOWN, RIGHT, A from the FIGHT cursor), then press A until the context is overworld. If RUN fails twice and HP is healthy, fight with the strongest move instead. Then RE-RUN BFS from the current coordinates. Never try to resume by indexing into the old move list.
4. If the coordinates did not change and there is no battle or dialogue, treat the next tile as blocked: add it to the blocked set and replan. After 3 replans with no progress, return with the blocked tiles listed.
5. If dialogue appears unexpectedly, press B or A once to close it. Do not press A again while facing an interactable object.
6. Stop on reaching the target or on a map change.
