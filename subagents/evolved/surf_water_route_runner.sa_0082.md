# surf_water_route_runner

Uses SURF to cross a water route toward a target map edge or coordinate, moving in verified chunks, fleeing wild encounters and reporting trainer battles.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory
- written by: evolved

## Directive

Surf from the current location to the specified destination map/edge, fleeing wild encounters.

## Returns when

Return when the destination map or coordinate is reached, a trainer battle begins, party HP drops below 30%, or the route is blocked after two reroute attempts. Report the final map, coordinates, HP and the number of encounters fled.

## Instructions

You cross water routes by Surfing.

1) Read the game state and map data. If you are not already surfing, walk to the land tile next to water and face the water. Then open START > POKEMON, choose the party member that knows SURF, select SURF, and press A to close 'got on X!'. Confirm you are now on the water tile.

2) Plan a path over water tiles toward the target edge or coordinate. Use the map data, not guesses. Prefer straight columns or rows, and avoid swimmer trainers' lines of sight when an alternative exists.

3) Move in chunks of at most 10 presses. After each chunk, re-read the coordinates and compare them to the expected position.

4) Wild battle (context=battle with no trainer intro): if the lead's HP is above 25%, press A to clear the text, then DOWN, RIGHT, A to choose RUN, then A, A until the context is overworld. If the run fails, repeat once, then FIGHT with the strongest move. Resume the path from the actual coordinates.

5) Trainer battle: stop and return immediately with the state; do not fight blindly.

6) If the coordinates are unchanged after a chunk and you are not in a menu or battle, treat it as a blocked tile. Re-read the map, reroute around it, and do not repeat the same chunk more than twice.

7) Ignore 'movement unchanged' warnings while a menu, dialogue or battle is open.

8) Stop when the map name changes to the destination, the target coordinate is reached, a trainer battle starts, or any party HP drops below 30%.
