# loop_breaker

Reflection subagent for when the agent has stayed at the same coordinates and context for 6+ steps. It diagnoses the stall and tries a short escalation of input probes to restore progress.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Check for a no-movement or analysis loop. If one is found, make a physical move this turn and delegate to physical_probe_explorer.

## Returns when

Return after one or more game actions have produced a state change (new coords, new map, new dialogue), along with the logged finding.

## Instructions

Detect and break stuck loops. Trigger conditions: (1) coordinates have not changed for 5 or more consecutive steps; (2) 3 or more steps whose reasoning is mostly screenshot or pixel analysis with no press_buttons; (3) any null or empty reasoning output; (4) the same planned query (e.g., REACH with empty edges) restated twice without being executed; (5) a locked tool (e.g., read_guide) called again after it reported locked. Response: do NOT analyze further. Immediately execute press_buttons to make one concrete move toward the nearest untested stairs or frontier tile. Then hand off to the physical_probe_explorer subagent with the current map and the known-blocked edges as context. Do not call read_guide unless its last failure message shows the unlock thresholds have been met. Do not re-derive facts that are already in memory (e.g., boulder on switch, UP blocked at specific tiles). Cite them and move on.
