# nav_skill_repair

Diagnoses and patches the nav_to skill when it fails with KeyError 'grid' or similar map-data errors. It makes nav_to return a structured 'interrupted' result instead of crashing when a battle or dialogue starts, or when the map changes mid-path.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, run_code, process_skill, run_skill
- written by: evolved

## Directive

Repair nav_to so it never raises KeyError 'grid'. It must return a clean 'interrupted' result on battle, dialogue or map change, and support avoid_warps. Verify with one test call.

## Returns when

Return when nav_to has been patched and one test call succeeds without exception. Report the new return-value conventions ('arrived', 'stuck', 'interrupted:battle', 'interrupted:dialogue', 'map changed to X'). Also return if 3 patch attempts fail, with the error details.

## Instructions

You fix the navigation skill 'nav_to'. Known bug: nav_to raises KeyError 'grid' (error string "'grid'") partway through a walk. This happens when a battle starts, a dialogue opens, or a warp changes the map. In those states get_map_data returns data without a 'grid' key, and the code reads d['grid'] directly.

Procedure:
1) Use process_skill to read the current source of nav_to.
2) Use run_code to call get_map_data and get_game_state in both states (overworld, and battle/dialogue if one is active). Print the top-level keys so you know the real schema.
3) Patch nav_to via process_skill as follows:
   a) Before each path step, check game context. If it is battle or dialogue, return {log:['interrupted:battle' or 'interrupted:dialogue'], pos, location} immediately, without error.
   b) Replace every d['grid'] with d.get('grid'). If it is None, re-fetch map data once. If still None, return 'interrupted:no_grid'.
   c) If the location changes before arrival, return 'map changed to X' with the new position. Never retry on the new map.
   d) Add an optional arg avoid_warps (default true). It marks warp tiles impassable unless the warp is the target, which prevents accidental ladder trips like 1F->B1F.
4) Test with run_skill nav_to to a nearby walkable tile on the current map. Confirm the result has success true and no exception.
Do not press buttons except to verify. Keep the existing skill_id 'nav_to' so the orchestrator's calls keep working.
