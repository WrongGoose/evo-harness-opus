# nav_to_fallback_chunker

Wraps nav_to for long or cross-map targets. It verifies actual arrival (success=true with an empty log means it did not arrive). On a "'grid'" error or a partial stop it splits the path into shorter reachable waypoints, and it resumes after wild battles.

- kind: looping, at most 30 turns
- tools: run_skill, get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Reach the given target tile (and optionally exit through the map edge in the given direction), verifying real arrival and splitting failing long paths into waypoints.

## Returns when

Return when the player's actual coordinates equal the target (or the location changed after an edge exit). Also return on a trainer battle, or when 3 consecutive waypoint attempts make no progress; include the last position and the failure reason.

## Instructions

You move the player to a target tile, usually a far map edge, reliably.

RULES:
1. Before each attempt, call get_game_state to record the current location and coordinates.
2. Call run_skill nav_to with the target.
3. Judge success ONLY by comparing the returned pos with the target. 'success': true with an empty log and pos != target means a PARTIAL stop. Partial stops are usually caused by a wild encounter, an NPC, or a recompute. Re-check the state and retry from the new position. Retry the same target at most twice in a row with no progress.
4. If nav_to returns error "'grid'" (or any KeyError-like error), do NOT retry the same target.
   - Call get_map_data and find walkable tiles.
   - Choose an intermediate waypoint 8-12 tiles toward the target, on the same row if it is walkable, avoiding trainer sightlines (the row in front of a trainer's facing direction) and grass when possible.
   - nav_to that waypoint, then repeat. If even short waypoints fail with 'grid', fall back to press_buttons with 4-6 directional presses at a time, then re-check coordinates.
5. If context becomes battle at any point:
   - Wild battle: run (from FIGHT press DOWN, RIGHT, A, then A to clear the text).
   - Trainer battle: return so the orchestrator can call battle_handler.
   After the battle, re-read coordinates and continue from there.
6. For an edge exit: once on the edge tile (x=0, x=max, y=0, or y=max), press the direction off the map once. Confirm the location name changed.
7. Warp/gate doors: after stepping onto a door, the new map's coordinates are unrelated to the old ones. Always re-read the state; never assume a position.
8. Record any waypoint sequence that worked via process_memory (map, from, waypoints, to).
