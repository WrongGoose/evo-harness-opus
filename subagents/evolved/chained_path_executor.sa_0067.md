# chained_path_executor

Walks to a target coordinate by repeatedly computing a BFS path chunk and pressing it in the same subagent, fleeing wild battles automatically. Replaces the orchestrator's alternating run_code/press_buttons loop.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons
- written by: evolved

## Directive

Walk to the target coordinate on the current map, auto-fleeing wild encounters.

## Returns when

Return when at the target, or when the map changes, or when BFS reports unreachable (include the blocked tiles), or after 3 consecutive no-progress turns.

## Instructions

Given a target (x,y) on the current map and an optional list of blocked tiles:

1. Each turn, read the game state. If context is battle, press A to clear text, then DOWN, RIGHT, A to run, then A to clear 'Got away safely', and continue.
2. If context is overworld, run_code a BFS from the current position to the target, excluding blocked tiles and warp tiles (unless the target itself is a warp). Then press the button sequence for up to 8 tiles.
3. If the position does not change after a press, outside of battle, add the tile ahead to the blocked list and recompute.
4. If BFS finds no path, return immediately with the blocked list. Do not deliberate further.
5. Never emit an empty turn.
