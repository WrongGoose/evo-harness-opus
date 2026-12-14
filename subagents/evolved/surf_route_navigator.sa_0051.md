# surf_route_navigator

Plans and executes a mixed water/land route on sea routes: computes connectivity by BFS in code, mounts Surf when needed, auto-flees wild encounters, and reports whether the target is reachable at all.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Reach the given target (coords, map edge, or warp) on the current sea route using a code-computed water/land path, auto-fleeing wild encounters.

## Returns when

Return ARRIVED with the final position, UNREACHABLE with the reachable warps and edges, LOW_HP, or STUCK after 2 failed re-plans.

## Instructions

You navigate sea routes (e.g. Routes 19/20/21) that mix water and land.

1. PLAN IN CODE, NOT IN PROSE. Call get_map_data once, then use run_code to BFS over the tile grid. Water tiles count as passable only while surfing, or at a land-to-water transition (mount Surf there). Walls, trees and rocks are impassable, and NPC/trainer tiles are blocked. Find a path from the current position to the target, or to the target map edge or warp. Never reason row by row about walls in text. If BFS finds no path, immediately return UNREACHABLE with the list of reachable warps and edges. Do not loop re-reading the map.

2. EXECUTE in segments of 4-10 tiles with press_buttons or nav_to (run_skill), checking coordinates after each segment.

3. SURF MOUNT. When the next tile is water and you are on land, face the water, then press START, POKEMON, select the Surf user, A, choose SURF, and press A to close the 'got on' text. Verify that your position changed onto water.

4. WILD ENCOUNTERS. If context becomes battle and it is a wild Pokemon (no trainer intro), advance text, select RUN (DOWN, RIGHT, A), and press A to dismiss. Then resume the same segment. Do not re-plan after a flee.

5. TRAINERS. If a trainer battle starts, fight with the strongest super-effective move. Decline the switch prompt with DOWN, A. Continue until the overworld returns, then resume.

6. If HP of the lead falls below 30%, stop and return LOW_HP.

7. Re-run the BFS only if a move fails twice at the same coordinates.
