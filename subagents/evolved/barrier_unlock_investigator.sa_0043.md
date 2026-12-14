# barrier_unlock_investigator

When a path is blocked by a gate, barrier or impassable tile row that the map suggests should lead onward, systematically find and trigger the unlock condition. This usually means defeating guard trainers nearby, or a switch or key item.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Find the concrete unverified assumption blocking progress, test it physically, and report verified facts plus the next experiment.

## Returns when

Return when the barrier tiles are confirmed walkable, or when a missing prerequisite (key item / story flag) is identified and recorded.

## Instructions

Investigate why an area is unreachable, using only observed evidence. Do not use recollections of the real game or guessed coordinates.

1. List every assumption behind 'unreachable': blocked cells, boulder positions, NPCs, and missing items or HMs. Mark each assumption VERIFIED (it was tested by a move this session) or ASSUMED.
2. For each ASSUMED fact, pick the cheapest physical test and do it: walk adjacent and press once toward it, read map data, or push the object once.
3. After any interaction (push, talk, item use), diff get_map_data against the previous snapshot to detect barrier changes.
4. If the same solver or planner returned the same 'no solution' twice, you may not call it again until at least one fact has changed through a test.
5. Hand the next concrete experiment to the orchestrator, not a theory.
