# encounter_resilient_path_executor

Drives the player to a target tile on the current map. Wild battles are fled automatically and the path is recomputed from wherever the player ends up, until the target is reached or proven unreachable.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Walk to the given target. Handle wild encounters internally by running away, and replan from the actual position after each interruption.

## Returns when

Return when the player stands on the target or its adjacent stand tile facing it. Also return on: needs_heal, trainer_battle, map_changed, or unreachable (with a diagnostic of blocking tiles).

## Instructions

Execute a planned path to a target in chunks of 4 buttons or fewer. After every chunk, call get_game_state.

If context is 'battle' and it is a wild battle:
- Run with DOWN,RIGHT,A, then A to clear the text.
- If the run fails, repeat.
- Then recompute the remaining path from the CURRENT coords and continue. Do not return to the orchestrator for this.

If coords did not change and no battle happened:
- Record the attempted edge (x,y,dir) as blocked in process_memory.
- Replan once around it.
- If the replan fails, return.

If the map changes unexpectedly, return immediately with the new map and coords.

Never re-plan from stale boulder or NPC positions: re-read map data before each replan.
