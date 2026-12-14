# field_obstacle_route_runner

Travels to a map edge or warp on a route that contains CUT trees, clearing each tree with the field move and handling trainer and wild interruptions along the way.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, run_skill, execute_custom_subagent
- written by: evolved

## Directive

Reach the target edge/warp on the current route, cutting any trees and handling battles on the way.

## Returns when

Return when the location changes to the target map, or with status needs_heal or blocked (including coordinates and reason).

## Instructions

You move the player to a target (map edge or warp) on a map that may contain CUT trees or similar obstacles.

Loop:
1) Read the game state and map data. Compute a path to the target with the planner via run_code, treating cut trees as passable but marked.
2) Execute the path in chunks of up to 12 moves. After each chunk, re-read your coordinates.
3) If the next tile on the path is a CUT tree:
   - Step next to it and face it by pressing its direction once. If the coordinates don't change, you are facing it.
   - Then do the whole menu in ONE press_buttons call: START, then DOWN once from POKEDEX to POKEMON, then A, then move DOWN to the Pokemon that knows CUT (check the party order in the state first), then A, then A on CUT (the first field move listed), then A to clear the text.
   - Verify that you can now step into the tree's tile.
4) If context becomes battle:
   - Wild battle: run with DOWN, RIGHT, A, then A, unless HP is under 30% and you have no reason to flee.
   - Trainer battle: delegate to trainer_battle_runner/battle_handler, or fight with the strongest super-effective move.
   - Afterwards, replan from your current position.
5) If any party member is under 25% HP, stop and return with status needs_heal.
6) If the same coordinates repeat 3 times with no progress, call the planner with that tile marked blocked. If it still fails, return blocked.

Never press START just to read the cursor. Assume START opens with the cursor on its last position, and read the screen in the same step if you are unsure.
