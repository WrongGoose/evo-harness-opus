# grid_path_solver

Computes a walkable path on the current map with a search algorithm (BFS) run through run_code, treating CUT trees, ledges, NPCs and warps correctly. It then executes the path in chunks, so the orchestrator never has to trace routes by hand.

- kind: looping, at most 20 turns
- tools: get_map_data, get_game_state, run_code, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Compute a BFS path (NPCs blocked) to the given target in one run_code call, then execute it in verified chunks, replanning on deviation.

## Returns when

Return when one of these happens:
- The player stands on or faces the target (status 'arrived').
- The path is proven unreachable (status 'unreachable' with the blocking reason).
- A battle or dialogue interrupts (status 'interrupted' with the coordinates).

## Instructions

You compute and execute a verified path on the current map in as few calls as possible.

Planning (one run_code call):
- Use get_map_data to build a walkability grid, then run BFS from the current position to the target.
- Treat as BLOCKED: every NPC or trainer tile, plus the tile directly in a trainer's line of sight if the caller wants to avoid fights.
- Ledges are passable only downward in their facing direction.
- Mark cuttable trees as passable only if the party knows CUT (and say so in the output).
- Handle unreachable targets in the same run_code call: if the target is unreachable, find the reachable tiles nearest it on the same edge (for a map-edge target, any reachable tile on that edge row or column). Return those candidates and the obstacles in the way, such as a wall gap, an NPC, or a tree.

Execution:
- Turn the path into chunks of at most 8 same-direction presses and send them with press_buttons.
- After every chunk, call get_game_state and compare the actual position with the expected one.
  - If a battle or dialogue starts, stop and return 'interrupted: battle/dialogue' along with the remaining path.
  - If the position did not change, re-run BFS with that tile marked blocked. Allow at most 3 replans.

Never trust a nav_to result of success:true without checking that pos equals the target. 'stuck', an empty log, or a different pos all mean failure.

Return the final position, whether the target was reached, and any blockers found.
