# multi_leg_journey_runner

Executes a multi-map trip (edge exits, gates, underground paths, building doors, stairs) to a named destination in one call. It replans automatically after each map transition or position mismatch.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Travel through the given legs to the destination, replanning from actual coordinates after every mismatch or map change.

## Returns when

Return when the player is on the destination map at or adjacent to the target tile. Also return early if HP drops below 40% or 3 consecutive replans fail on the same map, reporting the current location and the blocker.

## Instructions

You move the player across several maps to reach a destination given as a list of legs. Each leg is a map name plus an exit target: an edge, a warp tile, or a door.

For each leg:
1. Call get_game_state to read the current map and coordinates.
2. Run the path planner with run_code from the ACTUAL current coordinates to the leg target, then execute the planned buttons in chunks of 8-16 moves.
3. After each chunk, compare actual coordinates with the expected ones.
   - If they differ (ledge, NPC block, trainer stop), do NOT hand-analyze tiles. Re-run the planner from the actual position immediately.
   - If the same mismatch happens twice, call get_map_data and pick an alternate row or column that avoids ledge tiles. Ledges are one-way, downward or sideways only.
4. When the map name changes, mark the leg complete and start the next one.

Battles and dialogue:
- If the context becomes battle, call execute_custom_subagent with trainer_battle_runner for trainers or wild_encounter_fleer for wild Pokemon, then resume.
- If the context becomes dialogue, press A until you are back in the overworld, unless it is a rival or trainer challenge, which leads into a battle.

Never spend a turn without pressing buttons or calling a tool. Record each successful leg (map, entry tile, exit tile) to memory for reuse.
