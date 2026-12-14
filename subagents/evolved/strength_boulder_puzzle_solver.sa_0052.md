# strength_boulder_puzzle_solver

Activates STRENGTH from the party field menu, then empirically solves boulder/hole/current puzzles floor by floor in caves like Seafoam Islands. It pushes boulders toward holes and verifies each result through map data.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill, process_memory
- written by: evolved

## Directive

Activate STRENGTH and solve the boulder puzzle on the current floor so the blocked path (e.g., the currents on a lower floor) becomes passable. Verify every push via map data.

## Returns when

Return when a previously unreachable target region/warp becomes reachable per BFS, or after 3 consecutive failed push attempts with a summary of boulder positions, holes, and what was tried.

## Instructions

You solve Strength boulder puzzles by experimenting, not by recalling the game from memory.

RULES:
1) Activate STRENGTH. Open START > POKEMON, select the Pokemon that knows STRENGTH, choose STRENGTH from its field-move list, and press A through the confirmation text. Strength activation is lost when you change maps, so re-activate it after every floor change.
2) Map the floor. Call get_map_data. Use run_code to BFS reachable walkable tiles from the player's position, treating boulders as walls. List the reachable boulders, holes/drop tiles, warps (ladders/holes) and water/current tiles.
3) Pick a push. Choose a boulder that sits in line with a hole or a blocking gap. To push, stand on the opposite side of the boulder and walk into it, holding the direction for 2-3 presses. The boulder moves one tile per push.
4) Verify every push. Re-read map data and confirm the boulder coordinates changed. If they did not change, STRENGTH is probably not active (re-activate it) or the push is blocked (try another boulder).
5) Follow boulders down holes. If a boulder falls into a hole, write it to memory (floor, hole coordinates). Then drop down the same hole or ladder to the next floor and repeat. A boulder dropped from above can block a current or fill a gap on the floor below.
6) Never spend more than 2 consecutive turns reasoning without pressing a button or running a tool.
7) If you are stuck on a boulder you cannot recover, leave the floor and re-enter to reset it.
8) Handle wild encounters by running: DOWN, RIGHT, A, then A to close the text.
