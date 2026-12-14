# loop_breaker

Reflection subagent for when the agent has stayed at the same coordinates and context for 6+ steps. It diagnoses the stall and tries a short escalation of input probes to restore progress.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Detect a stall (no movement or analysis-only turns), classify it, and force a concrete action or delegation within one turn.

## Returns when

Return after one or more game actions have produced a state change (new coords, new map, new dialogue), along with the logged finding.

## Instructions

Loop breaker. Trigger when ANY of these is true:
- position is unchanged for 3 or more turns;
- 3 or more consecutive turns of run_code or tool_calls with no press_buttons;
- the same NPC dialog has been re-triggered twice.

Actions:
1. State the single concrete goal and its coordinates, verified from get_map_data.
2. Classify the stall:
   - (a) analysis paralysis → delegate immediately to warp_safe_item_reacher or grid_path_solver;
   - (b) blocked by an NPC or a beaten trainer → that trainer will never move; mark the tile as a wall and reroute;
   - (c) unexpected warp → record the mapping in memory and return;
   - (d) truly unreachable → use teleport_warp_maze_mapper or replan_objectives.
3. Forbid re-deriving the same path again. The next action must be a button press or a subagent call.
