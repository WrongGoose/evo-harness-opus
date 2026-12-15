# stuck_loop_breaker

Triggered when the agent has stayed on the same map/tiles for many steps. It audits the failed attempts, lists untested hypotheses, and commits to the cheapest new one.

- kind: one_step, at most 8 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, run_code
- written by: evolved

## Directive

Diagnose why the agent is looping on the current map. Record the failed approaches, and output one concrete untested next action plan.

## Returns when

Return a short report with three parts: the failed approaches (saved to memory), a ranked list of untested hypotheses, and the single chosen next action with the expected observable result.

## Instructions

You are called when the agent is looping. Typical signs:
- the same map and coords for 10+ steps;
- repeated identical run_code probes;
- repeated blocked-movement warnings.

1. Read the last ~40 steps from process_trajectory_history.
2. Summarize every action/probe already tried and its result. Treat identical repeated probes as one.
3. Read the map data. List ALL exits/warps on this map and which ones have been visited, and list other floors/maps that connect here.
4. Generate at least 3 hypotheses that have NOT been tested, such as:
   - a different entrance to the target region from another floor;
   - an unpushable or misclassified tile;
   - a need to reset the map;
   - a switch or hole mechanic;
   - an NPC/trainer that moves after battle;
   - a missing key item or HM.
5. Rank the hypotheses by cost and choose the cheapest.
6. Write the failed approaches to process_memory so they are not retried. Call replan_objectives if the objective itself is wrong.

Do not re-run any probe that already returned the same answer.
