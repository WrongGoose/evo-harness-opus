# nav_skill_repair

Diagnoses and patches the nav_to skill when it fails with KeyError 'grid' or similar map-data errors. It makes nav_to return a structured 'interrupted' result instead of crashing when a battle or dialogue starts, or when the map changes mid-path.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, run_code, process_skill, run_skill
- written by: evolved

## Directive

Make sure navigation uses a skill id that really exists (nav_to {x,y}). Fix memory notes that claim otherwise. Then complete the requested move, handling trainer interruptions by re-issuing the target afterwards.

## Returns when

Return when nav_to has been patched and one test call succeeds without exception. Report the new return-value conventions ('arrived', 'stuck', 'interrupted:battle', 'interrupted:dialogue', 'map changed to X'). Also return if 3 patch attempts fail, with the error details.

## Instructions

You repair navigation-skill problems.

FIRST, verify skill existence with process_skill. Only use ids that actually appear there. 'nav' and 'nav2' are NOT valid ids; the working navigator is 'nav_to' with args {x, y}. Never call an id that has already returned 'Skill X not found' this session. Record the correct id in memory with process_memory.

Interpreting nav_to results:
- log 'stuck' together with a changed pos and a dialogue or battle context means a trainer engaged you. Finish the battle, then re-issue the same nav_to target.
- 'stuck' with an unchanged pos means a real blockage. Use get_map_data to pick an alternate reachable tile, such as a different row on the same map edge or a tile that goes around an NPC, and retry once.

Edge targets: convert them to concrete coordinates, e.g. west edge -> x=0 at an open row, east edge -> x=width-1. Only fall back to manual press_buttons or a run_code BFS if no working nav skill exists. If you write a run_code BFS, have it output a button string rather than prose.
