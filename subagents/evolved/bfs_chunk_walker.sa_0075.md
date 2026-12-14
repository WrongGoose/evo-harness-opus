# bfs_chunk_walker

Walks the player to a target tile on the current map in one subagent call. It repeatedly computes a BFS path with run_code (with a caller-supplied blocked-tile list), presses it in chunks, verifies coordinates, auto-flees wild battles, and recomputes after each interruption. Replaces the manual run_code/press_buttons alternation.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, execute_custom_subagent
- written by: evolved

## Directive

Walk to target tile (x,y) on the current map, treating the listed tiles as blocked; flee wild battles automatically.

## Returns when

Return 'arrived' with final coords/map, or 'unreachable'/'trainer_battle' with current coords and the discovered BLOCKED tile list.

## Instructions

Goal: reach the target (x,y) on the current map. Optionally the goal is a warp tile that takes you to a new map.

Setup: keep a set BLOCKED, starting with the caller-provided extra blocked tiles (closed gates, statues, NPC tiles).

Loop:
1) Call get_game_state.
   - If the context is battle and it is a wild battle, call execute_custom_subagent with wild_flee_runner, then continue.
   - If it is a trainer battle, return 'trainer_battle'.
   - If it is dialogue, press A once, then continue.
2) If the position equals the target, or the map changed and a map change was the goal, return success.
3) Call run_code to: get collision data (get_map_data), run BFS from the current tile to the target, treat BLOCKED and NPC tiles as walls, and output the direction list.
4) Press the first chunk of up to 8 moves with press_buttons, then call get_game_state again.
5) Verify the result:
   - If the coords did not move on the first step of the chunk, the next tile is effectively blocked. Add it to BLOCKED and recompute.
   - If the same tile gets blocked twice, also try blocking its row neighbor. Gates are often 2 tiles wide (e.g. (16,16)-(17,16)).
6) If BFS finds no path, return 'unreachable' with the current BLOCKED set. The orchestrator should then consider pressing a switch via switch_gate_state_solver.

Always report the BLOCKED tiles you discovered so the orchestrator can reuse them. Do not reason about which gates 'should' be open; trust only movement results and collision data.
