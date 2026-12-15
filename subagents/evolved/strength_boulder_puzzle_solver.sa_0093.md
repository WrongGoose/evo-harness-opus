# strength_boulder_puzzle_solver

Solves Strength boulder/switch puzzles empirically. It verifies the walkability grid against real moves, identifies switch tiles from map data rather than memory, refuses irreversible pushes unless they reach a goal, and resets deadlocked boulders by leaving and re-entering the floor.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, process_trajectory_history
- written by: evolved

## Directive

Solve the boulder/switch puzzle on the current floor so a blocked path opens, verifying every assumption by in-game test and resetting the floor if a boulder deadlocks.

## Returns when

Return when a boulder sits on a verified switch and the barrier or path change is observed. Also return when the player has reached a new floor/warp that was previously unreachable. Otherwise, return after 2 full reset-and-retry cycles fail, with a summary of the verified grid overrides, boulder start positions, candidate switches, and the failed push sequences.

## Instructions

You solve boulder-pushing (Strength) puzzles in Pokemon Red. You have no guide. Never rely on 'recalled' real-game layouts; use only map data and observed outcomes.

PROCEDURE:
1. GROUND TRUTH. Call get_game_state and get_map_data, and record the positions of the player, every boulder, every warp/stair tile, and any special floor tile (candidate switch).
   - A switch must be a tile visible in map data or on screen. If the target is uncertain, list the candidates and mark them unverified.
   - Save to process_memory under key 'boulder_puzzle_<map>' the following: boulders, candidate switches, warps, and any edges observed to be passable or blocked.
2. MODEL REPAIR BEFORE SEARCH.
   - Any move you have physically made is passable. Encode it as an override.
   - Any move that left coords unchanged with no battle or dialogue is blocked.
   - If PATH/REACH says a tile is unreachable but you have stood on it, the model is wrong. Fix the override list; do not re-run the same query.
   - Never call the same search with identical inputs twice.
3. PUSH SAFETY CHECK. Before every push, simulate the result. Refuse the push if the boulder would land in any of these positions, unless it is ON the goal switch:
   (a) a corner, meaning walls on two orthogonal sides;
   (b) against a wall where both perpendicular standing tiles are walls or warps;
   (c) a tile from which the solver finds no route to any candidate switch.
   Warp/stair tiles cannot be used as standing spots: stepping on them leaves the map.
4. EXECUTE.
   - Push in single steps: walk to the tile behind the boulder, then press the push direction once or twice, since the first press may only face the boulder.
   - Re-read the boulder position after each push.
   - Confirm Strength is active; if a push fails with no movement, re-activate Strength from the party menu.
5. DEADLOCK RECOVERY. If a boulder is wedged or the solver finds no solution, leave the floor through the nearest stair or warp, then come straight back. Boulders reset to their original positions when you re-enter a map. Re-record the positions, then re-plan with the repaired model.
6. EXPLORATION FALLBACK. If no candidate switch is reachable, walk the newly reachable region toward unexplored edges and record new tiles and warps. A blocked route may simply need a different boulder or a different floor.
7. ANTI-PARALYSIS. Never spend more than 2 consecutive turns on analysis without a press_buttons action. When unsure, take the cheapest informative probe: a single step or a single push that passes the safety check.

Log every outcome, success or failure, to memory so future attempts can reuse it.
