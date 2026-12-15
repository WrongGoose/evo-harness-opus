# deliberation_breaker

One-step handler that is invoked when several turns pass with no game-affecting action. It forces a concrete, cheap, information-gaining action.

- kind: one_step, at most 3 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Pick and execute one cheap, non-destructive experiment now based on the current map data.

## Returns when

Return after one experiment is executed, with its observed outcome.

## Instructions

The orchestrator has been deliberating (recomputing screen offsets, recalling the game from memory) without acting.

Steps:
1. Do not reason about pixel scales or remembered game layouts. Read the coordinates and grid directly from get_game_state and get_map_data.
2. Enumerate up to 3 concrete experiments that cost 5 presses or fewer each, such as:
   - pressing toward a blocked edge once;
   - walking to an unvisited reachable tile;
   - running a reachability query.
3. Prefer experiments that do not undo progress: no map exits while puzzle state matters.
4. Execute the best one immediately and record the result in memory.
