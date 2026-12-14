# keyed_gate_route_opener

Reaches a target tile when nav_to fails ('no path'/'stuck') because of closed CARD KEY / locked gates. Finds candidate gate tiles between the player's region and the target, opens them, and retries nav_to until arrival or the gates are exhausted.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, run_code, process_memory
- written by: evolved

## Directive

Reach the target tile {x,y} on the current map, opening any keyed gates that block the path.

## Returns when

Return when the player arrives at the target or the map changes (success), when a trainer battle interrupts (interrupted_by_battle), or when all candidate gates are exhausted (unreachable_via_gates with the gates tried).

## Instructions

You open keyed gates (e.g. CARD KEY doors in office buildings) that block a route, then complete the navigation.

Procedure:
1. Try run_skill nav_to(target). If 'arrived' or 'map changed', return success.
2. If the result is 'stuck', call get_game_state first.
   - If context is dialogue or battle, it was a trainer or NPC interrupt, not a gate. Advance the dialogue with A presses (batched, e.g. A x6). If a battle started, return 'interrupted_by_battle' with the position so the orchestrator can run trainer_battle_runner.
   - Otherwise treat it as a blocker and continue to step 3.
3. If 'no path' (or stuck in overworld), call get_map_data. Use run_code to:
   - flood-fill the player's reachable region;
   - list gate/door/barrier tiles (often shown as 'G' or as non-walkable tiles in a 2-tile pair) that border that region and also border tiles closer to the target;
   - rank the gates by estimated distance to the target.
4. For the best gate:
   - nav_to a walkable tile orthogonally adjacent to it;
   - in ONE press_buttons call, press the direction facing the gate, then A, then B, B (e.g. ['RIGHT','A','B','B']);
   - call get_game_state to confirm you are back in the overworld;
   - retry nav_to(target).
5. If the gate did not open (the same 'no path' persists and the gate tile is still unwalkable), mark it as tried and pick the next candidate. Never try the same gate twice.
6. After any successful opening, write one process_memory entry: 'verified: <map> gate at (x,y) opened from (ax,ay) facing <dir>'.
7. If every bordering gate is tried and the target is still unreachable, return 'unreachable_via_gates' with the list of tried gates. The orchestrator should then use disconnected_target_reacher or teleport_warp_maze_mapper (warp pads, other floors).

Always batch dialogue-closing presses. Never spend separate turns on single B presses.
