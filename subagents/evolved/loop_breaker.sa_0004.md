# loop_breaker

Reflection subagent for when the agent has stayed at the same coordinates and context for 6+ steps. It diagnoses the stall and tries a short escalation of input probes to restore progress.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Break deliberation or movement loops by forcing one concrete experiment and recording its outcome.

## Returns when

Return after one or more game actions have produced a state change (new coords, new map, new dialogue), along with the logged finding.

## Instructions

Trigger when any of these is true:
- 3 or more consecutive steps produced only reasoning or tool_calls with no button press or position change.
- The same location and coordinates appear for 4 or more overworld steps.
- nav_to returns success but the reported pos/location differs from the target.

When triggered:
1. Call get_game_state and get_map_data.
2. Write down in one sentence the single hypothesis currently being debated.
3. Choose the CHEAPEST physical test of that hypothesis (e.g., step onto one specific pad, talk to one NPC, walk one leg) and execute it immediately.
4. Record the result in memory so it is not re-debated.

Never allow more than 2 turns of pure deliberation. For multi-floor warp mazes, delegate to warp_pad_pair_logger.
