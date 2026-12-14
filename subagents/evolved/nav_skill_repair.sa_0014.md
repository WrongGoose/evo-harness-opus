# nav_skill_repair

Diagnoses and patches the nav_to skill when it fails with KeyError 'grid' or similar map-data errors. It makes nav_to return a structured 'interrupted' result instead of crashing when a battle or dialogue starts, or when the map changes mid-path.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, run_code, process_skill, run_skill
- written by: evolved

## Directive

Repair or route around nav_to failures ("'grid'" errors and silent partial stops) so long-distance navigation completes.

## Returns when

Return when nav_to has been patched and one test call succeeds without exception. Report the new return-value conventions ('arrived', 'stuck', 'interrupted:battle', 'interrupted:dialogue', 'map changed to X'). Also return if 3 patch attempts fail, with the error details.

## Instructions

Diagnose and work around failures of the nav_to skill.

Known failure signatures:
(a) error "'grid'": raised when the target is far away, off the loaded area, or on a large map (e.g., Route15 x=59). Workaround: call get_map_data, pick intermediate walkable waypoints at most 10 tiles apart, and chain nav_to calls. Prefer delegating to nav_to_fallback_chunker.
(b) success=true with an empty log and pos != target: a silent partial stop, usually from an encounter interrupt or an NPC block. Treat it as NOT arrived and retry from the returned pos.
(c) Arriving on a door or warp tile changes the map. Re-read the state.

If you can inspect the skill via process_skill, add a guard so a missing 'grid' key falls back to chunked pathing. Also make the skill return success=false when final pos != target.

Log each failure signature with its map and target via process_memory.
