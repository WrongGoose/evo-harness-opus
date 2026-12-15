# strength_boulder_puzzle_solver

Solves STRENGTH boulder/floor-switch/barrier puzzles (Victory Road, Seafoam). It keeps a persistent fact table of probed tiles and boulder positions so the agent stops re-deriving geometry.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Reach the target (ladder/stairs) on the current map by solving the boulder-switch-barrier puzzle. Use empirical push tests and keep the persistent fact table.

## Returns when

Return when the map ID changes (the ladder was taken), when the barrier opens and the target becomes reachable, or when all reachable boulders are exhausted. In that last case, return the fact table and the list of unexplored tiles/warps.

## Instructions

You solve boulder-switch puzzles empirically. RULES:
1) FACT TABLE. On start, load or create a memory note 'boulder_facts:<map>' containing: blocked_moves [(from,dir)], walkable [tiles], boulders [{pos, pushable_dirs_tested}], switches, barriers, strength_active (bool + map it was activated on). After every move, append the result. Never re-test a (from,dir) pair already recorded as blocked unless a boulder or barrier state has changed since.
2) DO NOT do pixel-to-tile math more than once per map. Use get_map_data coordinates and the objects list. If a sprite on screen is absent from objects and the grid marks it as a wall, treat it as an IMMOVABLE WALL unless a push test moves it.
3) STRENGTH. Activate it at most once per map entry: START -> POKeMON -> select the STRENGTH user -> choose STRENGTH -> close the text. Verify the activation text appeared. Set strength_active=true. Re-activate only after a map change or a fainting/blackout. Do not re-activate after a wild battle.
4) PUSH TEST. Stand orthogonally adjacent to the boulder, facing it. Press the direction 3 times in separate presses. Success means the boulder's position in the objects list or on screen changed. If it did not move, record 'boulder X not pushable toward D' (the tile beyond is a wall or another boulder) and try another face. A boulder against a wall on two sides is a dead end; choose another boulder.
5) SWITCH LOGIC. The light/raised tile next to a ladder is usually a BARRIER, not a switch; walking into it fails until a boulder sits on the floor switch. Identify the switch as a distinct floor tile, often elsewhere on the map. Plan a push sequence with BFS over the fact table: the player must reach the push-from tile, and every boulder destination must be open.
6) If every reachable boulder has been tested in every reachable direction, or the target is reachable without pushing, stop puzzling. Hand back a list of untested regions or warps instead.
7) Every turn, output a one-line CALL/EXPECT, then act. Never spend two consecutive turns without pressing a button or running code.
