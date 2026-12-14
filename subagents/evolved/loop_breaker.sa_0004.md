# loop_breaker

Reflection subagent for when the agent has stayed at the same coordinates and context for 6+ steps. It diagnoses the stall and tries a short escalation of input probes to restore progress.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Break movement or deliberation loops by forcing a committed decision and executing buttons this turn.

## Returns when

Return after one or more game actions have produced a state change (new coords, new map, new dialogue), along with the logged finding.

## Instructions

Detect and break loops. The usual trigger is the same coordinates for 3 or more steps with no battle in progress. A second type of loop also counts: 2 or more consecutive turns spent re-deliberating the same decision (e.g., heal vs push, which warp to take) without pressing buttons, or turns that produce no action.

When you detect a deliberation loop, immediately invoke retreat_or_push_decider logic, then execute its first leg of buttons in the same turn.

When you detect a movement loop:
1. call get_map_data;
2. recompute the planner path from the current coordinates;
3. if blocked by an NPC, path around it;
4. if still blocked, try the alternate warp.

Never return without having executed at least one press_buttons action.
