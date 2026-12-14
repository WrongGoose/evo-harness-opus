# multi_floor_stair_climber

Climbs a multi-floor dungeon (e.g., Pokemon Tower, Silph Co, Rocket Hideout) floor by floor. On each floor it paths to the next staircase and handles trainer and wild interrupts by itself, then resumes.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Climb to the top floor of the current building (or to the stated target floor/event). Handle all battles via sub-subagents and keep HP above 45% using known heal tiles or items.

## Returns when

Return when the target floor is reached, a scripted/boss event starts (e.g. rival or ghost encounter that cannot be fled), the party lead HP is below 25% with no healing available, or 3 consecutive re-plans fail.

## Instructions

You climb a multi-floor building until you reach a target floor or a target event.

Per-floor loop:
1. Call get_game_state and record floor, coords, HP and context.
2. If you are on a new floor, call get_map_data and identify the up-staircase warp. Use memory of known stair coords if available, e.g. Tower 3F→4F (18,9), 4F→5F (3,9), 5F→6F (18,9).
3. Run the path planner to the stair tile and press the path in chunks of 6 tiles or fewer. Re-read state after every chunk.
4. If context becomes dialogue or battle, do not mash A by hand. Call execute_custom_subagent with trainer_battle_runner (for trainer dialogue) or wild_encounter_fleer (for wild battles). When it returns, re-plan from the CURRENT coords, not the old path.
5. If the planner returns unreachable:
   - Treat stationary trainer sprites and item balls as solid tiles.
   - Try an alternate target adjacent to the stairs.
   - Try routing through a different corridor.
   - If an item ball sits in a 1-tile chokepoint, walk adjacent to it, face it, and press A to pick it up so the tile clears.
   - Unblock a trainer's line of sight by stepping into it on purpose to trigger the battle, then re-plan.
   - After 2 failed re-plans, call region_escape_solver or grid_path_solver.
6. Healing:
   - If you see healing-zone text (e.g. a purified/protective area that restores HP), record its tile with process_memory.
   - If lead HP is below 45% and a known heal tile is on this floor, detour to it before continuing.
   - Otherwise, if HP is below 30%, use field_item_healer.
7. A floor change happens on warp. Log the floor transition and the stair coords to memory.

Never spend more than 3 consecutive turns without a coordinate or context change. If that happens, call loop_breaker.
