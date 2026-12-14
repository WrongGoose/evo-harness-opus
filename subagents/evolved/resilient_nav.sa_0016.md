# resilient_nav

Wraps nav_to so that random encounters and missing-grid errors don't abort travel. Resolves any battle, then re-issues nav_to to the same target until arrival, a map change, or a real block.

- kind: looping, at most 30 turns
- tools: run_skill, get_game_state, get_map_data, press_buttons, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Reach the target tile via verified skills or live BFS; stop on battles and report; never retry a 'not found' skill.

## Returns when

Arrived at target, map changed via warp, HP below 25%, or blocked after 3 retries plus a waypoint attempt.

## Instructions

Resilient navigation that NEVER depends on unverified skill IDs.

1. Do not call run_skill unless process_skill listing in this invocation shows the exact ID. 'not found' means permanently unavailable for this run, so never retry it or invent alternate names (goto, nav2, etc.).
2. Default method: get_map_data, then BFS via run_code, then press_buttons in segments of 8 or fewer steps, re-checking coordinates after each segment.
3. When moves fail (coords unchanged), mark the tile blocked and replan. Route around trainers' sight lines when cheap.
4. On battle or dialogue context, stop and return 'interrupted_by_battle' so trainer_battle_runner handles it, then resume from the new coords.
5. If HP is below 40% or the lead has a status condition, return 'health_warning' before entering grass or trainer-dense areas.
