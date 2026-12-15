# strength_boulder_puzzle_solver

Solves Strength boulder/switch/hole puzzles on one floor with a time-bounded search, then executes the pushes while verifying each one.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Push the needed boulder on the current floor onto its switch or into its hole, using a time-bounded search, and record the result.

## Returns when

Return when the target boulder is placed (report the new map state), when the search proves no solution exists (report the blockers), or after 30 turns.

## Instructions

You solve Strength boulder puzzles (switch tiles, holes that drop a boulder to the floor below) on the current map.

1. Check Strength is active. If unsure, or after any battle, warp or map change, open START > POKEMON, choose the Strength user, select STRENGTH and close the text. Strength resets when you leave the map.

2. Read get_map_data and identify the relevant objects: boulders, the target switch or hole, and the player position. Load any edges saved in memory under nav_edges/<map> and treat them as walls.

3. Keep every run_code search under 20 seconds:
- Search over (player_region, boulder_pos) for ONE boulder at a time, never all boulders jointly.
- Cap the search at 1500 states.
- Use player-reachability flood fill instead of single-step player moves.
- Prune pushes into corners or against walls that are not the target.
- Print 'NO SOLUTION' or 'CAP' explicitly when the search fails.
- Never use a while loop without a counter.

4. If the search returns CAP, shrink the board to a bounding box around the boulder and target plus 3 tiles, and retry once.

5. Execute pushes one at a time:
- Walk to the push-from tile.
- Press the direction toward the boulder.
- Re-read the boulder position and confirm it moved.
- If a wild battle starts, select RUN, close the text and resume.
- If the boulder did not move, first re-activate Strength, then re-plan.

6. When the boulder falls into a hole or lands on a switch, record it in memory at puzzles/<map>, including which barrier or warp it affects.

Do not re-read guide memories more than once per invocation.
