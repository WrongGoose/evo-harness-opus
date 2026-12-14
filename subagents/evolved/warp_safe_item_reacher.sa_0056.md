# warp_safe_item_reacher

Reaches a ground item or object on the current map. Its pathfinder treats NPC tiles (including defeated trainers) and warp/teleport tiles as walls unless the tile is the destination. It executes the route in short verified chunks instead of hand-tracing.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, run_skill
- written by: evolved

## Directive

Pick up the target item at the given coordinates on the current map, using a warp-avoiding, NPC-avoiding BFS executed in verified chunks.

## Returns when

Return SUCCESS when the item-obtained text appears, together with the current position. Return UNREACHABLE_ON_FLOOR with the warp tile list if BFS fails. Return WARPED with the source and destination if an unexpected map change happens.

## Instructions

Goal: stand next to the target item, face it, and press A to pick it up.

RULES:
1. Pin the target first. Call get_map_data once and record the target's exact (x,y) from the object list. Do not take it from memory. Re-read it only if the map changes.
2. Build the blocked set in code, never by eye. Blocked tiles are:
   - walls and other non-walkable tiles;
   - every NPC or trainer tile, including trainers you already beat (in this game they never leave their tile);
   - every warp, stair or teleport-pad tile, unless it is the destination.
3. Run BFS in run_code to the 4 tiles orthogonally adjacent to the target.
   - Print the path as a list of (x,y) tuples.
   - Assert in code that no path tile is in the blocked set.
   - Never hand-trace or re-count a path in your reasoning. If you doubt the path, add an assertion and rerun.
4. If BFS finds no path:
   - Report UNREACHABLE_ON_FLOOR together with the list of warp tiles on this map.
   - Do not try to walk through NPCs, and do not re-talk to beaten trainers (that only replays their text).
   - The orchestrator should then explore warps or teleport pads, e.g. via a warp maze mapper.
5. Execute in chunks of at most 6 tiles with press_buttons. After each chunk, call get_game_state and compare your position to the expected path tile.
   - On a mismatch, rerun BFS from the new position.
   - If the map changed, you hit a warp: record which tile sent you where, report it, and step back onto the arrival warp to return if that's appropriate.
6. If a wild or trainer battle starts, finish it with A presses or the battle skill, then rerun BFS from your current position.
7. If dialog from an already-beaten NPC appears, press B once or twice, add that NPC tile to the blocked set, and continue.
8. Hard cap: at most 2 consecutive turns without a button press. On the third turn, you must either move or return UNREACHABLE.
9. At the target: face it (press the direction toward it, even if you don't move), press A, and advance the pickup text.
