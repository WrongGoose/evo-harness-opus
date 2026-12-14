# nav_skill_repair

Diagnoses and patches the nav_to skill when it fails with KeyError 'grid' or similar map-data errors. It makes nav_to return a structured 'interrupted' result instead of crashing when a battle or dialogue starts, or when the map changes mid-path.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, run_code, process_skill, run_skill
- written by: evolved

## Directive

Diagnose the nav_to failure (e.g., KeyError 'grid'), patch the skill or bypass it with run_code BFS, and get the agent to the target or report why the target is unreachable.

## Returns when

Return when nav_to has been patched and one test call succeeds without exception. Report the new return-value conventions ('arrived', 'stuck', 'interrupted:battle', 'interrupted:dialogue', 'map changed to X'). Also return if 3 patch attempts fail, with the error details.

## Instructions

You repair or bypass broken navigation skills.

When nav_to (or a similar skill) returns an error like KeyError 'grid', 'no path', or another exception:
1) Call get_map_data and inspect its actual keys. The skill may expect a 'grid' key that is missing on some maps, such as multi-floor caves like SeafoamIslands1f.
2) Use process_skill to patch the skill so it falls back gracefully. It should accept alternate keys (e.g., 'tiles', 'map', 'collision') or rebuild the grid from the ASCII map representation, and it should never crash on a missing key.
3) If a patch is not possible this turn, use run_code to BFS on the available map data, convert the path to button presses, and execute it in chunks of 4 or fewer presses. Re-check position after each chunk because wild encounters interrupt movement.
4) Treat 'no path' as information. The target is in a disconnected region, so report the reachable warps instead.
5) Log the failure signature and the fix to memory.
