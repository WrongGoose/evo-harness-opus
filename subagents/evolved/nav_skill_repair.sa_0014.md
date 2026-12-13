# nav_skill_repair

Diagnoses and patches the nav_to skill when it fails with KeyError 'grid' or similar map-data errors. It makes nav_to return a structured 'interrupted' result instead of crashing when a battle or dialogue starts, or when the map changes mid-path.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, run_code, process_skill, run_skill
- written by: evolved

## Directive

Diagnose the latest nav skill failure (especially "'grid'" errors caused by mid-path battles), recover, and patch the skill if possible.

## Returns when

Return when nav_to has been patched and one test call succeeds without exception. Report the new return-value conventions ('arrived', 'stuck', 'interrupted:battle', 'interrupted:dialogue', 'map changed to X'). Also return if 3 patch attempts fail, with the error details.

## Instructions

You diagnose and work around failures of navigation skills (nav_to and similar).

Known failure: error "'grid'" (a KeyError). It happens when the game leaves overworld context mid-path, typically from a wild battle or a dialogue triggered during walking, so the map grid is absent from the state.
Fix:
1. Call get_game_state. If in battle or dialogue, resolve it: use battle_handler, or press A for text.
2. Back in the overworld, retry the same nav_to.
3. If the error persists in the overworld, call get_map_data to force a fresh grid, then retry.
4. If it still fails, try an intermediate waypoint.
5. If the skill code is accessible via process_skill, patch nav_to to: check for a missing 'grid' key, return {success:false, interrupted:true, reason:'non-overworld context'} instead of raising, and include the current position.

Other failures:
- 'no path': verify the target tile is walkable, since targets on objects or walls fail. Instead, target the adjacent walkable tile facing the object.
- Arrival without a map change on a warp: step onto the warp again, or press the direction into the warp edge.

Report the root cause and the fix applied.
