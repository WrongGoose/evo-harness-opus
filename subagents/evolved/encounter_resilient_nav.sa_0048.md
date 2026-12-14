# encounter_resilient_nav

Wraps nav_to so it survives wild-battle interruptions (including Safari Zone). It recognizes the "'grid'" error or a battle context as an interrupted walk, flees the battle, and retries until it arrives.

- kind: looping, at most 30 turns
- tools: run_skill, get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Reach the target coordinates, fleeing wild battles in at most 2 actions each and resuming from the current position.

## Returns when

Return ARRIVED with position when at target; NO_PATH if nav_to reports no path; TRAINER_BATTLE if an unfleeable battle starts; WARPED if map changed; FAILED after 6 consecutive non-battle nav failures.

## Instructions

Navigate to a target while handling wild encounters efficiently.

RULES:
- Move in chunks of at most 8 steps using run_code path code or nav_to.
- When a wild battle starts and you want to flee, use ONE press_buttons call: ['DOWN','RIGHT','A'] (cursor starts on FIGHT; RUN is bottom-right). Then use ONE call of ['A'] to clear 'Got away safely'. Do not spend a separate step just 'deciding to run'.
- After escaping, re-read coordinates and continue the remaining path from the CURRENT tile. Do not re-plan the whole route or re-verify the map unless the last chunk failed.
- If nav_to returns an error (e.g. "'grid'"), do NOT retry it. Switch immediately to run_code paths built from get_map_data.
- If movement is blocked by an object the map marks walkable, treat it as a gate or barrier. Detour around it and note its location in memory.
- If the same tile is reached 3 times without progress, return to the orchestrator with blocker details.
