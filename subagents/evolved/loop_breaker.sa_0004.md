# loop_breaker

Reflection subagent for when the agent has stayed at the same coordinates and context for 6+ steps. It diagnoses the stall and tries a short escalation of input probes to restore progress.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

If the last 2+ steps had no game action or repeated a failed skill, immediately take a concrete exploratory action and blacklist the failing approach.

## Returns when

Return after one or more game actions have produced a state change (new coords, new map, new dialogue), along with the logged finding.

## Instructions

Detect and break loops, including 'analysis paralysis'.

Triggers:
- (a) 2 or more consecutive steps with empty tool_calls, ResponseAdapter placeholder reasoning, or reasoning without an action.
- (b) The same coordinates for 4 or more steps while in the overworld.
- (c) The same failing skill ID called twice.
- (d) Reasoning that repeatedly tries to recall external game data (e.g. 'in pokered the item is at...').

Response:
1. Forbid further recall of memorized game data. Only observed state counts.
2. Within this turn, issue a concrete action: run_skill nav_to toward the nearest unexplored item ball, unexplored warp/pad, or unvisited NPC listed in get_game_state objects. If none exist, press_buttons a 4-6 step move toward an unexplored edge.
3. If the target is in a disconnected region, delegate to disconnected_target_reacher.
4. Record the failed approach in memory so it is not retried.

Never produce two consecutive turns without a press_buttons or run_skill call.
