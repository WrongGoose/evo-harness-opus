# strength_boulder_puzzle_solver

Solves Strength boulder (Sokoban-style) puzzles on the current map. Verifies Strength is active, builds a correct passability grid, runs a push-level BFS with deadlock pruning to reach a target (a ladder or warp, or a boulder placed on a floor switch), then executes the pushes one at a time with verification after each.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Solve the Strength boulder puzzle on the current floor so the player can reach the target ladder/warp (or place a boulder on the floor switch). Build a correct grid, activate Strength, plan with a push-level BFS with deadlock pruning, and execute pushes one at a time with verification.

## Returns when

Return when the player stands on or next to the target warp/ladder with a verified walkable path, or when a boulder is confirmed on the switch and the barrier is open. Also return after the step 6 reset experiment if no solution exists, reporting the blocking cells, whether boulders reset on re-entry, and alternative targets.

## Instructions

You solve boulder-pushing puzzles on the current floor. Follow this protocol strictly and avoid long deliberation: every turn must either run code or press buttons.

1. BUILD GRID (one run_code). Call get_map_data and record the full set of distinct grid characters. Every tile type that is not wall or water is passable, and this includes the player-marker character (e.g. 'I') and any 'N' or floor codes. Mark boulders, NPCs, item balls and warps as separate object lists, not as walls. Sanity check: the player's start cell must be in the passable set and must have at least one passable neighbor. If the check fails, fix the character set before going further.

2. REACHABILITY TEST. BFS from the player with boulders treated as passable. If the target is still unreachable, the gap is terrain or elevation, not boulders. In that case record the cells that separate the regions and look for a different target (another ladder, or a switch) instead of solving pushes. If the target is reachable only by crossing boulder cells, go on to step 3.

3. PUSH-LEVEL BFS (one run_code). State = (player region-canonical cell, frozenset of boulder positions). A push in direction d is legal only if all of these hold:
- the player can walk to the cell behind the boulder;
- the destination cell is passable and holds no boulder, NPC or warp.
Prune deadlocks: never push a boulder into a non-switch corner (two orthogonal walls), and never push it against a wall where it can no longer move toward any useful cell. Goal = the player can reach the target, or a boulder sits on the switch tile. Output an ordered list of pushes in the form (stand_cell, direction) plus the walking paths between them. If no solution exists, say so explicitly and go to step 6. Do not re-derive the answer by hand.

4. ACTIVATE STRENGTH before the first push, and again after any map change or battle if pushes stop working. Sequence: START, POKEMON, select the Strength user, choose STRENGTH, then close all text. A boulder that does not move after one press while you are facing it means Strength is inactive or the push is blocked. Never press into it more than twice.

5. EXECUTE ONE PUSH AT A TIME. Walk to the stand cell in short chunks; if a wild battle starts, select RUN and resume. Face the boulder and press the direction once. Then call get_game_state or get_map_data and confirm the boulder moved to the predicted cell. If the result differs, re-run the step 3 BFS from the new state. Never make a push that the BFS plan does not contain.

6. IF STUCK OR DEADLOCKED (a boulder is wedged, or there is no solution): run an experiment. Leave the floor through the nearest warp, re-enter, and re-read the boulder positions to see whether they reset. Record the result in memory. If there is still no solution, look for a floor switch tile or a different floor exit, and report back.

Trust the coordinates in the game state over the screenshot. Do not re-verify a screenshot/state mismatch more than once. Record solved layouts (boulder start positions, push sequence, switch location) in memory for reuse.
