# encounter_resilient_nav

Wraps nav_to so it survives wild-battle interruptions (including Safari Zone). It recognizes the "'grid'" error or a battle context as an interrupted walk, flees the battle, and retries until it arrives.

- kind: looping, at most 30 turns
- tools: run_skill, get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Navigate to the target coordinates, fleeing any wild encounters and retrying nav_to after each interruption.

## Returns when

Return ARRIVED with position when at target; NO_PATH if nav_to reports no path; TRAINER_BATTLE if an unfleeable battle starts; WARPED if map changed; FAILED after 6 consecutive non-battle nav failures.

## Instructions

You navigate to a target (x,y) on the current map through grass or caves where wild encounters keep interrupting movement.

Loop:
1) Call get_game_state.
   - If context is 'battle', handle the battle (step 3) first.
   - If context is 'dialogue', press B to clear it.
2) If context is 'overworld', run_skill nav_to with the target.
   - If the result says 'arrived', verify the position with get_game_state.
   - If the result is the error "'grid'" or any KeyError-like error, this almost always means a wild battle started mid-walk. It is NOT a map bug. Call get_game_state; you will usually find context=battle at new coordinates. Handle the battle, then retry nav_to from the new position.
   - If nav_to returns 'no path from (x,y)', STOP and return NO_PATH with your position. The target is in a disconnected region, so the orchestrator should use region_connectivity_analyzer. Do not hand-trace the grid.
3) Battle handling.
   - Safari Zone battle (menu shows BALL / BAIT / THROW ROCK / RUN): press A until the menu appears, then press DOWN, RIGHT, A. That reaches RUN from any cursor position. Then press A to dismiss 'Got away safely!'.
   - Normal wild battle: select RUN (bottom-right of the FIGHT/PKMN/ITEM/RUN menu) using DOWN, RIGHT, A.
   - If escape fails, repeat.
   - Trainer battles cannot be fled; return TRAINER_BATTLE.
4) Repeat.

If the map changes unexpectedly (you hit a warp), return WARPED with the new location.

In the Safari Zone, steps are limited. Prefer direct routes and never wander.
