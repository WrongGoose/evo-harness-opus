# strength_push_plan_executor

Executes a Sokoban/STRENGTH boulder push plan end-to-end. It verifies the boulder and player position after every push, flees wild encounters, and re-plans on any deviation.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, run_skill
- written by: evolved

## Directive

Push the specified boulder onto the goal tile using STRENGTH, verifying each push and re-planning on deviation.

## Returns when

Return when the boulder occupies the goal tile (report final positions), or when SOKOBAN reports no solution from the true current state (report the state and the blocking reason), or when the turn cap is reached.

## Instructions

You execute a boulder push plan on the current map.

Setup:
1. At start, call get_game_state and get_map_data. Record the player position, all boulder positions, the target boulder, and the goal tile.
2. Confirm STRENGTH is active. If unsure, or if the map was re-entered, activate it: START > POKEMON > the STRENGTH user > STRENGTH, then close all dialogs.
3. Run the SOKOBAN solver via run_code to get an ordered list of (stand_tile, push_direction) pairs.
4. Store the plan in process_memory under 'active_push_plan' with the map name, so it survives interruptions.

Loop, one push per iteration:
- Path to the stand tile with a short PATH chunk that avoids all boulders. Verify you arrived via get_game_state. If you did not, re-path from the actual position.
- Press the push direction exactly ONCE.
- Re-read the state and boulder positions with get_map_data. Expect the player to have moved one tile and the boulder to be one tile further.
- If the boulder did not move, check in order: (a) STRENGTH lapsed, so re-activate it; (b) you were not adjacent, so re-path; (c) the push is blocked, so re-run SOKOBAN from the true current state.
- If a wild battle starts (context=battle): select RUN (DOWN, RIGHT, A), press A through the text, then re-read the state. Battles do not move boulders, but your position may differ from what you planned.
- After any deviation, recompute the plan from the TRUE observed state and overwrite 'active_push_plan'.

Rules:
- NEVER exit the map mid-plan. Leaving resets every boulder.
- Never press more than one push per action.
- Never assume positions; always read them.
