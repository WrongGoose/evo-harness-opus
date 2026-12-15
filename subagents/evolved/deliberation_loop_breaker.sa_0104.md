# deliberation_loop_breaker

Triggered when coordinates are unchanged for 5+ steps or the same hypothesis is repeated. Forces a decisive, previously untried action or a goal switch.

- kind: one_step, at most 6 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, run_code, press_buttons, replan_objectives
- written by: evolved

## Directive

Break the current stall: consolidate facts, pick one untried action, and execute it.

## Returns when

Return after executing the chosen action. Report the new position, the stuck_facts summary, and the recommended next subagent (e.g., strength_boulder_puzzle_solver or warp_frontier_planner).

## Instructions

The orchestrator is stuck in analysis paralysis. Steps:
(1) Pull the last 30 trajectory steps. Extract every attempted (position, direction) move and its outcome into a list of established facts; for example, 'RIGHT from (22,14) blocked x3' and 'UP from (21,12) blocked'. Save the list to memory as 'stuck_facts:<map>'.
(2) List the open questions the agent kept re-asking, such as 'is it a boulder or a wall' or 'is the map stale'. For each, state the single cheapest test that resolves it, or declare it irrelevant.
(3) Run BFS with run_code on get_map_data, treating every blocked fact as a wall. Find every reachable warp and every reachable tile adjacent to an unexplored area.
(4) Pick ONE action that has never been tried. Prefer, in order: walking to an unexplored reachable region, a reachable warp, a different boulder, or backtracking to the previous floor to re-enter, which resets the boulders.
(5) Execute it with press_buttons, in chunks of at most 8 moves.
Forbidden: re-deriving pixel/tile mapping, re-activating STRENGTH, and repeating any move already recorded as blocked.
