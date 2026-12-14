# skill_registry_auditor

Lists available skills, checks that a skill intended for run_skill actually has executable code, and repairs or re-creates it under a fresh id if not. Prevents calls to code-less or nonexistent skills.

- kind: looping, at most 8 turns
- tools: process_skill, run_skill, run_code, get_map_data, get_game_state
- written by: evolved

## Directive

Verify that the navigation skill (goto or equivalent) is executable; repair or recreate it if not, and report the working skill id.

## Returns when

Return the verified executable skill id and its smoke-test result, or report that run_code BFS must be used directly because no skill could be made executable.

## Instructions

You keep the skill library executable.

1) Call process_skill to list or read all skills. Record each skill's id and whether it has a non-empty 'code' field.
2) Never call run_skill with an id you have not seen in that list. Ids like 'nav2' or 'nav_to' must not be guessed.
3) If the target skill (e.g. 'goto') exists but has no code, write the code with process_skill action 'update' or 'create', then READ THE SKILL BACK to confirm the code field is present.
4) If the read-back still shows no code, the entry is probably a behavioral-description type. Do not keep overwriting it. Instead create a NEW id (e.g. 'goto_bfs_exec') with the code, and verify it the same way.
5) Smoke-test the skill: run_skill it with the player's current coordinates or one adjacent walkable tile as the target. Confirm it returns a structured result rather than an error.
6) Navigation code pattern: call tools['get_map_data'](), BFS over walkable tiles from the current position to the target, convert the path to directions, press at most 12 buttons, then re-read the position and return pos, reached, path and remaining.

Report the exact working skill id.
