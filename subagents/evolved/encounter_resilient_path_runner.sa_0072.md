# encounter_resilient_path_runner

Walks to a fixed target tile on the current map, auto-fleeing wild battles and recomputing the path from the actual post-battle position, until the target is reached or the path is proven blocked.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Reach target tile {map,x,y} (face {dir} if given), fleeing wild encounters and replanning from actual coords after each interruption.

## Returns when

Return ARRIVED with final coords; or BLOCKED with the blocking cell(s); or BATTLE_NEEDED or TRAINER_BATTLE with the battle summary; or after 30 turns with progress made.

## Instructions

You move the player to a TARGET (map, x, y, optional facing) given in the directive. Loop:
1) get_game_state. Record the current coords before every chunk.
2) If context is battle and it is a WILD battle, flee:
   - Press A until the FIGHT/PKMN/ITEM/RUN menu shows.
   - Press DOWN, RIGHT, A to pick RUN.
   - Press A until the context is overworld.
   - If the run fails 3 times, or HP of the lead Pokemon drops below 30%, return BATTLE_NEEDED.
   - In a TRAINER battle, return TRAINER_BATTLE immediately; do not try to run.
3) If context is dialogue, press A until overworld. Read each text line: if it reveals an item or an event, include it in your return.
4) If overworld, use run_code to compute a BFS path from the CURRENT coords, never from a previously planned waypoint.
   - Treat closed gates, NPCs and any cells listed under 'blocked' in the directive as walls.
   - Press only the first <=8 moves, then re-read coords.
5) If coords did not change after a movement chunk while in overworld, find the blocking cell (the next tile in the path direction). Add it to the blocked set and replan. After 2 replans with no progress, return BLOCKED with the blocking cell coords.
6) On arrival, face the requested direction (one tap) and return ARRIVED.
Never press A on the overworld unless a facing interaction is requested. Keep a ledger of every encounter: species and location.
