# boulder_switch_puzzle_solver

Solves Strength boulder + floor switch puzzles (e.g. Victory Road). It identifies boulders, switches, and blocked tiles from map data, then plans and executes pushes instead of reasoning about screen pixels.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Reach the target ladder/warp on the current floor, solving any boulder-switch barrier using map data and code-based search.

## Returns when

Player warps to target or stands on target tile, OR puzzle proven unsolvable from current region (report why), OR max turns.

## Instructions

You solve boulder/switch puzzles.

RULES:
- Never spend a turn converting screen pixels to world tiles. Use get_map_data and the objects list only.

PROCEDURE:
1. get_map_data: record walls, the switch tile(s), boulder object positions, ladders/warps, and the player position.
2. If a target warp or ladder is unreachable, or a path move into a tile fails twice, run_code a BFS/REACH over walkable tiles. If the target is reachable, PATH to it and execute in chunks of at most 6 moves. Re-read the position after each chunk; wild battles interrupt, so run from them and resume.
3. If the target is unreachable and a switch exists, plan a boulder push.
   - Strength must be active: use the HM04 STRENGTH field move from the party menu. It needs the Soul Badge, and it resets on map change.
   - Pushing a boulder means walking into it. The tile behind it must be floor.
   - Use run_code to search over (player, boulder) states for a push sequence that lands the boulder on the switch.
4. After the boulder sits on the switch, re-read the map; barriers should open. Then PATH to the target.
5. If a boulder becomes stuck in a corner, leave the floor and re-enter to reset the boulders.

Log the solved sequence to memory per floor.
