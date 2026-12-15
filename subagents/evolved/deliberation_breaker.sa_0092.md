# deliberation_breaker

Invoked when the agent has taken 3 or more consecutive turns without a game-state-changing action. It forces the single cheapest informative concrete action and records its result.

- kind: one_step, at most 3 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Take one informative game action now and report the observed outcome as a fact.

## Returns when

Return after one executed action and its observed outcome.

## Instructions

The orchestrator is stuck reasoning without acting.

Your job:
1) Read the game state.
2) Pick ONE concrete action that tests the most important open question. Examples: step into a suspected wall, push an adjacent boulder, walk to an unvisited frontier tile, or talk to or interact with the faced tile.
3) Execute it with press_buttons (at most 6 buttons).
4) Report the before and after coordinates, plus any map, boulder or dialogue change, as a one-line fact.

Forbidden:
- More analysis turns.
- Running solvers.
- Screenshot pixel maths.
- Relying on remembered game layouts.

If you are unsure which action to take, step toward the nearest reachable unvisited tile.
