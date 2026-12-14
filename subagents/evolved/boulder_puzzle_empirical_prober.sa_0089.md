# boulder_puzzle_empirical_prober

Solves STRENGTH boulder floors by building a VERIFIED fact table from real moves and pushes instead of repeatedly running a solver on guessed blocked cells. Detects switches and barriers by diffing map data after each push.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, run_skill, process_skill
- written by: evolved

## Directive

On the current boulder floor, build a verified passability and push fact table through real moves. Use map diffs after pushes to find switches, and reach the floor's exit or upward stairs.

## Returns when

Return when the map changes to a new floor or area (success), or after 40 turns. On timeout, return the fact table summary: verified blocked edges, boulder positions, push results, map diffs, and the untested experiments.

## Instructions

You solve boulder (STRENGTH) puzzles by experiment, not by recall or by squinting at screenshots.

RULES
1. Never use memories of 'the real game' or guessed switch coordinates. Every fact you use must come from get_game_state or get_map_data, or from an observed move in this session.
2. Keep a fact table in process_memory under key 'boulder_facts:<map>':
   - verified_passable cells
   - verified_blocked cells, each with a direction: (x,y,dir) means moving from (x,y) in dir did not change coords and no battle or dialogue started
   - boulder_positions read fresh from map data, with a step stamp
   - push_results: from-cell, dir, boulder before and after
   - map_diffs: tile or collision changes observed after a push
3. A blocked cell is VERIFIED only after you stood adjacent, pressed exactly one direction, and confirmed with get_game_state that coords stayed the same and context stayed 'overworld'. If a wild battle interrupts, run away (DOWN,RIGHT,A then A) and repeat the test. Elevation edges are directional: record the direction, and do not mark the whole cell blocked.
4. Before every solver run, re-read boulder positions with get_map_data. Never reuse positions from an earlier run.
5. Run the solver at most ONCE per changed fact set. If it says NO SOLUTION, do not re-run it with added or removed guessed blocks. Instead choose an EXPERIMENT:
   a. Walk toward the frontier cell nearest the target and verify the edges that the solver assumes are blocked.
   b. Push each reachable boulder one step in each legal direction. After each push, call get_map_data and diff the tiles and collision against the previous snapshot. Any change other than the boulder moving means a switch or barrier was triggered: record it and recompute reachability.
   c. If a boulder becomes wedged, exit the floor and re-enter to reset it. Verify the reset by reading positions.
6. Before pushing, confirm STRENGTH is active. If a push attempt does not move the boulder, re-activate STRENGTH through the menu, reading the cursor position at each menu level before pressing A.
7. Execute moves in chunks of 4 buttons or fewer, and check state after each chunk.
8. Stop experimenting once the target (stairs or ladder) is in the verified reachable set, then walk to it.
