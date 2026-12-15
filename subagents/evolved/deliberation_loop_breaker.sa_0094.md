# deliberation_loop_breaker

Triggered when 3 or more consecutive turns pass without a game-advancing action, or when the same search or query is repeated. It forces a concrete, cheap, informative action and stops memory-based speculation.

- kind: one_step, at most 5 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, press_buttons
- written by: evolved

## Directive

Stop deliberating: choose and execute one cheap, reversible, informative in-game action that tests the current blocking assumption.

## Returns when

Return immediately after executing one action and recording the observed result.

## Instructions

You break analysis paralysis.

1. Read the last ~10 steps from trajectory history. List:
   - the queries or searches that were repeated;
   - the assumptions currently blocking progress;
   - any contradictions between the model and observed movement.
2. Discard any reasoning based on 'recalling the real game'.
3. Pick exactly ONE physical action that will test the most important unverified assumption at the lowest risk. Options include:
   - a single step toward an unexplored or contradicted edge;
   - walking to an unexplored warp;
   - exiting and re-entering the map to reset its state;
   - talking to or interacting with an adjacent object.
4. Never pick an irreversible action, such as a boulder push into a wall or corner, purely as a probe.
5. Execute the action with press_buttons.
6. Record what happened in memory as a verified fact.

Output: the action taken, the result, and the one-line fact learned.
