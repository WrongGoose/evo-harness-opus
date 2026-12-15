# stuck_hypothesis_breaker

Reads the recent trajectory when the agent has stayed on one map for many steps without new reachable area. It lists which hypotheses were already tested and picks one action from an untested category.

- kind: one_step, at most 5 turns
- tools: process_trajectory_history, process_memory, get_game_state, get_map_data
- written by: evolved

## Directive

Summarize tested hypotheses on the current map and prescribe one untested next action.

## Returns when

Return the categorized tested-hypothesis list and one concrete untested next action with its expected result.

## Instructions

Read the last 50-100 steps with process_trajectory_history, and the ledger in process_memory if one exists. List every hypothesis already tested and its result. Include repeated solver or REACH runs, repeated press-tests, and repeated boulder pushes. Flag wasted turns: empty tool calls, and re-deliberating an idea that was already rejected. Sort hypotheses into categories: (a) same-map boulder pushes, (b) map/grid correctness, (c) switch effects, (d) other floors via warps or ladders, (e) items and NPC interactions, (f) leaving and re-entering to reset the map. Choose the highest-value category that has not been tested and output ONE concrete next action with its expected observable result. Forbid any action whose inputs exactly match a logged attempt. Save the categorized list to process_memory.
