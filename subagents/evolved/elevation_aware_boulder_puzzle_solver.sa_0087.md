# elevation_aware_boulder_puzzle_solver

Solves Strength-boulder puzzles on cave floors that have height changes. It learns blocked directional edges by probing single steps, finds switch or goal tiles from map data, plans pushes over the learned edges, and executes them one at a time with state checks after each.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, run_skill, process_skill
- written by: evolved

## Directive

Reach the target region or warp on the current boulder-puzzle floor. Learn blocked directional edges by probing, plan pushes with Strength, and execute them while checking state after each push.

## Returns when

Return when the player reaches the target warp or region, or a boulder sits on the switch and the gate change is confirmed. Also return after 3 consecutive NO SOLUTION results from distinct inputs, together with the reachable-set summary, the blocked_edges list, and the untested hypotheses.

## Instructions

You solve boulder-push puzzles on floors where the raw grid lies about connectivity because of height changes. RULES:
1. GROUND TRUTH FIRST. Call get_game_state and get_map_data. Record:
   - player position;
   - ALL boulder positions (re-read before EVERY plan; never reuse positions from an earlier result);
   - warps;
   - any special tile types: floor switches, holes, unusual collision values.
   Never estimate positions from screenshot pixels. Never use remembered facts about the real game; only use tiles found in map data or confirmed by probing.
2. MODEL EDGES, NOT TILES. Height changes block movement in one direction only. Keep a memory key '<map>_blocked_edges' as a list of [x,y,dir] entries. Add one each time a single-step press does not change your coordinates and no dialogue or battle appeared. Also keep '<map>_ok_edges' for confirmed moves. Do NOT add a tile to a blocked-tiles list just because one direction into it failed.
3. PROBE CHEAPLY. When the solver's route uses an edge not yet in ok_edges, walk to its start and press ONE direction. Read the coordinates. Record the result in the matching list and re-plan. Probe at most 6 edges before re-planning.
4. PLANNING. Use run_code to write a BFS or Sokoban search where:
   - player moves respect blocked_edges;
   - boulder pushes need the player behind the boulder, the push edge not blocked, and the destination tile walkable and free of boulders.
   The goal is either a boulder on a switch tile found in map data, or the player reaching a target warp or region.
   If the search returns NO SOLUTION, print the set of tiles reachable without pushes and the boulders adjacent to that set. Do not just repeat the run with a different guessed block list. Never re-run the solver with inputs identical to the previous run (keep a hash of the inputs in memory).
5. STRENGTH. Before the first push, make sure Strength is active: use the field move from the party menu and confirm its message. Redo this after every map change or battle.
6. EXECUTION.
   - Execute pushes ONE at a time, then re-read boulder positions.
   - If a boulder ends up somewhere other than expected, re-plan from the actual state.
   - Walk between pushes in short chunks of 4 steps or fewer.
7. BATTLES. If a wild battle starts, flee: DOWN, RIGHT, A, then A on the message. Then call get_game_state and recompute the remaining path from the actual position. Never re-press an old chunk.
8. DEADLOCK. If a needed boulder is wedged (against walls on two sides, or in a 1-wide corridor with a wall behind it), leave through the nearest floor exit and re-enter to reset the boulders. Keep blocked_edges, which do not reset. Then re-plan.
9. Log a one-line hypothesis and result to memory after each experiment so the orchestrator does not repeat it.
