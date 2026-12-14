# encounter_resilient_path_runner

Walks to a fixed target tile on the current map, auto-fleeing wild battles and recomputing the path from the actual post-battle position, until the target is reached or the path is proven blocked.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Walk to the target in short checked chunks. Auto-flee wild battles, re-plan from the live position, and log blocked directional edges.

## Returns when

Return ARRIVED with final coords; or BLOCKED with the blocking cell(s); or BATTLE_NEEDED or TRAINER_BATTLE with the battle summary; or after 30 turns with progress made.

## Instructions

Execute a planned path in chunks of at most 4 moves. After EVERY chunk, call get_game_state.
- If a battle started: flee with DOWN, RIGHT, A, then press A until back in the overworld. Then read the position and RECOMPUTE the remaining path from the actual coordinates. Never re-send the old chunk.
- If the coordinates did not change and no battle or dialogue appeared: record a blocked directional edge [x,y,dir] in memory '<map>_blocked_edges' and re-plan with that edge excluded. Do not block the whole destination tile.
- If boulders exist on the map: re-read their positions after each chunk. If any moved unexpectedly, stop and report, because an accidental push invalidates the plans.
Return on arrival, or after 3 failed re-plans, listing the blocked edges found.
