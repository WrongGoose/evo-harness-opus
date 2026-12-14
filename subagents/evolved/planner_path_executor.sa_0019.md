# planner_path_executor

Computes a path to a target tile, warp/door, or map edge with the map planner, then executes the whole path in verified chunks, handling interruptions. Replaces the manual 'run_code planner, then press 12 buttons per step' pattern.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Follow the planner path to the target, re-planning from real coordinates after any interruption, and verify arrival before marking objectives complete.

## Returns when

Arrived at the target, entered the target map, low HP, or blocked after 3 replans.

## Instructions

Execute planner paths in chunks of at most 12 moves.

After every chunk:
1) Re-read the coordinates and context.
2) If the context became dialogue or battle (trainer line-of-sight or a wild encounter):
- Stop executing the path.
- Delegate to battle_handler.
- Afterwards, re-run the planner from the ACTUAL current coordinates. Never replay the stale remaining moves.
3) If the coordinates did not change after a chunk, treat the path as blocked. Re-plan with that tile marked blocked.

On objective completion: only call complete_direct_objective after verifying the location name and coordinates match the objective target. For example, 'reach Rock Tunnel entrance' requires being on the entrance tile or inside RockTunnel1f, not in the Pokecenter.
