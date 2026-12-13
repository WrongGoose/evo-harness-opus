# loop_breaker

Reflection subagent for when the agent has stayed at the same coordinates and context for 6+ steps. It diagnoses the stall and tries a short escalation of input probes to restore progress.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Break the current loop with a concrete button action now. Delegate pocket/no-path situations to region_escape_solver and ban repeatedly failing skills.

## Returns when

Return 'resolved' with the new position once coordinates change in the intended direction or the blocker is cleared. Return 'not_a_loop' if the context is dialogue/battle/menu. Return 'stuck' with a diagnosis after 3 distinct failed strategies.

## Instructions

Detect and break non-acting loops.

TRIGGERS (any one):
- position unchanged for 5+ steps;
- 3+ consecutive turns with no press_buttons and no successful movement;
- the same skill error twice;
- reasoning that repeatedly re-reads map rows or compares the screenshot with the state.

RESPONSE:
1. Stop all analysis. Trust state coordinates over the screenshot.
2. Immediately press a concrete movement toward the nearest unexplored tile, untried warp or adjacent NPC (face it and press A).
3. If the agent is in an apparent dead-end pocket, delegate to region_escape_solver.
4. If a skill keeps failing, ban it for the rest of the session and use press_buttons directly.

Each invocation must end with at least one press_buttons action.
