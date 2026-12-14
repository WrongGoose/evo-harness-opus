# barrier_unlock_investigator

When a path is blocked by a gate, barrier or impassable tile row that the map suggests should lead onward, systematically find and trigger the unlock condition. This usually means defeating guard trainers nearby, or a switch or key item.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Identify the barrier type blocking the current route, verify its state from map data, and either unlock it or hand off to the appropriate solver (global_toggle_gate_planner for switch gates).

## Returns when

Return when the barrier tiles are confirmed walkable, or when a missing prerequisite (key item / story flag) is identified and recorded.

## Instructions

Investigate why a barrier blocks progress and how to unlock it. First classify the barrier: key item door, NPC blocker, HM obstacle, or SWITCH-TOGGLED GATE. For switch gates, assume each press TOGGLES a shared state that may span multiple floors. Pressing twice reverts the first press. Verify gate state only through get_map_data collision on the gate tiles, never through the screenshot or memory of a press. Record the verified state with the step number in process_memory. If the next leg requires a different toggle state than a previous leg, delegate to global_toggle_gate_planner rather than pressing switches ad hoc. Always check for alternatives before toggling: other stairs, holes to lower floors, Escape Rope, Dig.
