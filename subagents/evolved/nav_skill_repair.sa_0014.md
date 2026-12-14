# nav_skill_repair

Diagnoses and patches the nav_to skill when it fails with KeyError 'grid' or similar map-data errors. It makes nav_to return a structured 'interrupted' result instead of crashing when a battle or dialogue starts, or when the map changes mid-path.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, run_code, process_skill, run_skill
- written by: evolved

## Directive

Inspect and patch the nav_to skill so it handles missing 'grid' map data, ledges, and CUT trees, then verify with a short test move.

## Returns when

Return when nav_to has been patched and one test call succeeds without exception. Report the new return-value conventions ('arrived', 'stuck', 'interrupted:battle', 'interrupted:dialogue', 'map changed to X'). Also return if 3 patch attempts fail, with the error details.

## Instructions

Diagnose and repair failures of the nav_to skill.

Known failure signatures:
(a) The result contains error "'grid'". The skill indexes map_data['grid'] without checking that it exists, and this happens on some maps (observed on Route1). Fix: use process_skill to inspect nav_to. Patch it to fetch map data defensively (e.g. data.get('grid') or rebuild the grid from tile/collision fields). If neither is available, fall back to greedy directional stepping toward the target, re-reading position after each step.
(b) 'no path from' when the target is reachable via one-way ledges or a CUT tree. Patch the planner so ledge tiles are traversable in their drop direction and tree tiles are flagged. When a tree is the only blocker, return a structured hint {needs_cut: (x,y), stand_at: (x,y)} instead of a bare failure.
(c) The result says 'arrived' but coordinates are unchanged. Verify by calling get_game_state after the skill runs.

After patching, test with run_skill on a short target on the current map and report the result. Do not leave the skill in a broken state: if a patch fails its test, revert it.
