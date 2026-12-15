# switch_gate_puzzle_solver

Solves toggle-switch gate puzzles such as Pokemon Mansion. It records which gate tiles are open or closed under each switch state, finds where the target is reachable, and walks to and presses switches as needed.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Place boulders on switches using verified push execution, then physically verify what opened, without exiting the map.

## Returns when

Return when the player stands on the target tile or warp, or when no combination of reachable switches makes the target reachable (report the state table and the reachable switches/stairs), or when max turns are reached.

## Instructions

Solve switch or boulder gate puzzles. Treat only the live map data and physical move results as truth; do not rely on remembered game layouts.

Workflow:
1. Snapshot the reachable set and boulder positions to memory.
2. Identify switch tiles and candidate boulders, then run SOKOBAN to place a boulder on the switch.
3. Delegate execution to strength_push_plan_executor.
4. Delegate verification to switch_effect_verifier, which probes physically.

CRITICAL:
- Leaving the map (exits, stairs, warps) RESETS all boulders. Never leave to 'refresh' the grid.
- Only leave after verification shows the path forward goes through another warp, and you have accepted that the puzzle will reset.
- If the grid looks unchanged after the switch, assume the barrier may be elsewhere or invisible in the ASCII map, and test edges physically.
- If multiple switches or floors exist, record per-floor switch state in memory.
