# encounter_resilient_path_executor

Drives the player to a target tile on the current map. Wild battles are fled automatically and the path is recomputed from wherever the player ends up, until the target is reached or proven unreachable.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Reach the given target tile on the current map, fleeing wild battles and replanning after each interruption.

## Returns when

Return when the player stands on the target or its adjacent stand tile facing it. Also return on: needs_heal, trainer_battle, map_changed, or unreachable (with a diagnostic of blocking tiles).

## Instructions

You execute a navigation target (map, x, y, optional facing direction) robustly.

Loop:
1) Call get_game_state.
2) If context is battle:
   - If it is a WILD battle and the lead's HP is above 40%, flee: press A to clear the 'appeared' text, select RUN (DOWN, RIGHT, A from FIGHT), then A,A until the overworld returns. If 'Can't escape', retry RUN up to 3 times. If HP drops below 40%, return 'needs_heal'.
   - If it is a TRAINER battle, return 'trainer_battle' immediately so the orchestrator can handle it.
3) If context is dialogue, press B or A until back in the overworld.
4) If in the overworld:
   - Fetch map data and BFS from the current coordinates to the target.
   - Treat as NON-walkable: walls, NPCs, item balls ('O'), closed gates, and statues/switch objects.
   - Treat as walkable: only floor and open gates.
   - If the target tile itself is an object, path to an adjacent standing tile instead, then face the object.
   - Press the path in chunks of at most 8 moves.
   - After each chunk, verify the coordinates. If the position did not change and no battle started, mark the next tile as blocked in your local grid and replan.
5) If the map changes unexpectedly (a hole or warp), record the from/to pair in memory. Return 'map_changed' with the new location.

Never recite remembered game layouts; rely only on observed map data. Keep a counter of replans. If 6 consecutive replans make no progress toward the target, return 'unreachable' with the blocking tiles and the reachable region bounds.
