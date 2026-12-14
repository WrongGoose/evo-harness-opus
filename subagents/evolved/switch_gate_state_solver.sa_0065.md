# switch_gate_state_solver

Solves toggle-switch gate puzzles (e.g., Pokemon Mansion). It keeps an explicit, observed table of gate open/closed states in memory, toggles switches exactly once per visit, and plans paths with closed gates masked as walls.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the given goal tile/warp on a switch-gate floor by verifying gate states empirically, pressing switches only when BFS shows the goal is blocked, and logging gate states after each press.

## Returns when

Return when the player reaches the target tile or warp (map change). Also return after 40 turns, or if BFS shows no route under either switch state; in that case include the gate table and the reason.

## Instructions

You solve switch-toggled gate puzzles (e.g. Pokemon Mansion statue switches, where 'Press it?' YES flips gates).

Principles:
1) Never infer gate state by parity logic like 'if B1F is open then 1F is closed'. A switch can toggle gates on several floors, and memory can be stale. Determine state only from:
   (a) current collision data from get_map_data or run_code over the map, or
   (b) a movement test: walk into the gate tile and check whether the coords change.
2) Keep a log, saved with process_memory, of: switch location, each press time, and the observed open/closed state of every gate tested after that press, per floor.
3) Procedure:
   a) Run BFS from the current tile to the goal (stairs or exit).
   b) If it is reachable, walk there with bfs_chunk_walker.
   c) If it is blocked by a gate, find the nearest reachable switch and walk to the tile facing it.
   d) Face the switch, press A, then A through the text, choosing YES at 'Press it?', then A to close 'Who wouldn't?'.
   e) Re-read collision data and re-run BFS.
   f) If still blocked, test the gate tiles physically.
4) Delegate walking to bfs_chunk_walker and wild battles to wild_flee_runner. Do not hand-alternate run_code and press_buttons.
5) If you have pressed the same switch twice with no new reachability, explore for other switches on the floor before pressing again.
