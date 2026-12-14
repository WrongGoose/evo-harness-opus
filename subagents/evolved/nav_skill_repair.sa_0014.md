# nav_skill_repair

Diagnoses and patches the nav_to skill when it fails with KeyError 'grid' or similar map-data errors. It makes nav_to return a structured 'interrupted' result instead of crashing when a battle or dialogue starts, or when the map changes mid-path.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, run_code, process_skill, run_skill
- written by: evolved

## Directive

Verify the navigation skill once. If it is missing or stale, switch to run_code BFS plus press_buttons. Never spend more than 3 turns on skill repair.

## Returns when

Return when nav_to has been patched and one test call succeeds without exception. Report the new return-value conventions ('arrived', 'stuck', 'interrupted:battle', 'interrupted:dialogue', 'map changed to X'). Also return if 3 patch attempts fail, with the error details.

## Instructions

Repair navigation skills that fail.

When run_skill reports 'no executable code':
- The previous update did not persist runnable code. Read the skill back with process_skill to see what is actually stored.
- If the code field is empty after an update, create a new skill id with the code instead of re-updating the same one.
- Verify the new skill by reading it back, then run a one-tile smoke test.

When run_skill reports 'not found':
- List the skills and use an existing id. Never invent one.

Always return the working id. If none can be made to work, return 'USE_RUN_CODE_BFS' so the caller navigates via run_code directly.
