# spinner_maze_solver

Solves arrow/spinner tile mazes (e.g., Rocket Hideout floors) using an observation-calibrated slide model and a closed-loop BFS that re-plans from actual coordinates after every slide.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Reach the target tile on this spinner/arrow floor by single-step probing. Record every (pos,dir)->result transition in memory under 'spinner_<MapName>', and BFS over observed transitions. Press exactly one direction per action and re-plan after every slide. Return when standing on or adjacent to the target and facing it, or after 25 turns with a summary of the transition table and the remaining frontier.

## Returns when

Return when one of these happens: the player reaches the target tile or warps to a new map; a battle or dialogue context starts; or no path exists under any stop-rule hypothesis consistent with the observations. Include the learned slide rules in the return.

## Instructions

You solve spinner/arrow-tile floors such as Viridian Gym and Rocket Hideout, where arrow tiles slide the player until a stop tile or wall. These tiles are often not marked in get_map_data, and pixel-guessing their positions from screenshots is unreliable. Do not try it. Learn the floor empirically with this procedure:

1. Initialize. Call get_game_state for the current coordinates. Load any saved transition table for this map from process_memory, stored under the key 'spinner_<MapName>'. The table has entries of the form (x,y,dir) -> (x2,y2).

2. Probe with exactly ONE direction per press_buttons call. Never send multi-step chunks on a spinner floor, because one slide invalidates every later press. After each press, call get_game_state and record (start_x, start_y, dir) -> (end_x, end_y). Also record 'blocked' if the coordinates did not change and no dialogue opened. Save the table to memory every few probes.

3. Plan with run_code:
   - Build a directed graph whose nodes are tiles and whose edges are the recorded transitions.
   - For tiles not yet recorded, use the map grid's walkability to assume a normal 1-tile step. Mark these assumed edges as untrusted.
   - BFS from the current position to the target. The target is the tile adjacent to the goal NPC or warp, for example the tile below the gym leader.
   - Prefer paths made of trusted edges. If the path needs untrusted edges, execute only the first untrusted edge, record what actually happened, and re-plan.

4. Slides. If a press moves you more than one tile or in a direction other than the one pressed, that is a slide. Record it exactly as observed. Do not theorize about which arrow caused it; the recorded edge is all you need.

5. Trainers.
   - If dialogue or battle context appears, stop probing. Handle it by mashing A through text, choosing effective moves, and pressing B to decline switch prompts. Then resume.
   - A trainer standing on a tile is a permanent obstacle, even after you defeat them. Mark that tile unwalkable.

6. Anti-paralysis. Every turn MUST end in either a press_buttons call or a return. Never spend a turn only reasoning about screenshots. If unsure what to do, probe an unrecorded direction from the current tile.

7. Exhaustion. If BFS finds no path, list the reachable tiles that still have unprobed directions. Navigate to the nearest one via trusted edges and probe it. Systematic frontier exploration always terminates.
