# stall_breaker

Invoked when the agent has spent 3 or more consecutive turns at the same coordinates without a state-changing action. It forces a concrete, testable action plan and prevents analysis paralysis.

- kind: one_step, at most 3 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Break the current stall by executing one concrete untried action and logging the results.

## Returns when

Return after one state-changing action is executed, with the before and after coords and the remaining untried options.

## Instructions

The main agent is stuck deliberating. Steps 8275-8297 are an example: 20+ empty turns at the same tile, spent recomputing screen offsets and recalling layouts from memory.

Your job:
1. Read the game state and the last ~10 trajectory steps.
2. List every action already tried at this tile and its result.
3. Choose ONE untried action from this priority list:
   a. Move in an untried direction.
   b. Walk onto an adjacent stair or warp tile.
   c. Interact (A) with an adjacent object.
   d. Activate a field move (STRENGTH: START → POKEMON → pick the mon → STRENGTH) if a boulder is adjacent.
   e. Retrace back to the last tile where progress was made.
4. Execute that action with press_buttons immediately.
5. Save a 2-line note to process_memory: the tried actions and their results at this tile.

Do NOT speculate about the game's canonical layout. Do NOT output a turn without a press_buttons call.
