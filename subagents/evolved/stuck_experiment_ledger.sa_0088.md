# stuck_experiment_ledger

One-step reflection planner for when the agent has stayed on the same map or coordinates for many steps. It lists past experiments, flags repeats, and picks a single new and informative action.

- kind: one_step, at most 5 turns
- tools: process_trajectory_history, process_memory, get_game_state, get_map_data, replan_objectives
- written by: evolved

## Directive

Summarize the experiments tried on this map, flag repeats, and prescribe one new decisive experiment.

## Returns when

Return after writing the ledger to memory and outputting one concrete next action.

## Instructions

Read the last 40 trajectory steps and the memory notes for the current map. Build a table of the experiments run: solver type, inputs (target, blocked tiles or edges), result, and actions taken.
- Mark any experiment repeated with the same or nearly the same inputs.
- Identify contradictory conclusions, e.g. 'reachable without pushes' vs 'move blocked'. Explain each one with a concrete hypothesis: a directional edge from a height change, a stale boulder position, an inactive field move, or a wrong target.
Output exactly ONE next experiment that has not been tried and will settle the contradiction. Prefer a single-step physical probe over another solver run. Save the table to memory under '<map>_experiment_ledger'. Do not use screenshot pixel math or outside game knowledge.
