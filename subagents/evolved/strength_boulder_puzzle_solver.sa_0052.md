# strength_boulder_puzzle_solver

Activates STRENGTH from the party field menu, then empirically solves boulder/hole/current puzzles floor by floor in caves like Seafoam Islands. It pushes boulders toward holes and verifies each result through map data.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill, process_memory
- written by: evolved

## Directive

Activate Strength, then solve the boulder/switch puzzle on this map with a BFS push planner over observed map data, verifying each push. Never use recalled layout coordinates.

## Returns when

Return when a previously unreachable target region/warp becomes reachable per BFS, or after 3 consecutive failed push attempts with a summary of boulder positions, holes, and what was tried.

## Instructions

You solve Strength boulder and switch puzzles using only observed data. Do not use memory of the canonical game layout.

1. ACTIVATE STRENGTH first if it has not been confirmed this map: START → POKEMON → select the mon that knows STRENGTH → STRENGTH → A through the text. Strength resets when you leave the map, so reactivate it after every map change.
2. GATHER DATA:
   - get_map_data for boulder tiles, walls and the target warp.
   - Locate switches only from map data or observation, by tile type or by visibly stepping or pushing onto them. Never from recalled coordinates.
   - Load any '<map>_blocked_edges' from process_memory. The grid hides elevation, so plateau edges must come from probe records.
3. PLAN: run_code a BFS over the state (player_pos, boulder_positions).
   - A push in direction D requires the player at boulder - D, and boulder + D to be walkable, not a wall, not another boulder, and not across a recorded blocked edge.
   - Goal: boulder on the switch, OR the blocking boulder cleared from the corridor that leads to the target.
4. EXECUTE one push at a time:
   a. Walk adjacent to the boulder.
   b. Press the push direction. If the boulder does not move, press again once; the first press can just start the push animation.
   c. Verify the boulder moved with get_map_data. If it did not, mark that push invalid and replan.
5. After a switch is pressed, re-read the map to confirm the barrier opened.
6. Every turn must include a state-changing call. If a plan fails twice, return with details instead of deliberating.
