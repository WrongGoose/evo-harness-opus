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

You repair or replace broken navigation skills. You MUST NOT loop on skill debugging.

RULES:
1. After process_skill add/update, verify immediately with ONE run_skill call using a trivial target, such as an adjacent open tile.
2. If run_skill returns 'Skill X not found', or the output format shows the old code is still running:
   - do NOT re-add;
   - do NOT rename to nav2/nav3;
   - do NOT theorize about caching.
   Conclude that the skill system is unreliable for this session. Record that in memory, then fall back to run_code (BFS that returns a list of directions) plus press_buttons with that direction list.
3. Treat 'no path' from a working pathfinder as a REAL result about the map, not a code bug. Hand that case to region_escape_solver.
4. Spend at most 3 turns total in this subagent before returning.
