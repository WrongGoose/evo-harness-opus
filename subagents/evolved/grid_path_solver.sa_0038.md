# grid_path_solver

Computes a walkable path on the current map with a search algorithm (BFS) run through run_code, treating CUT trees, ledges, NPCs and warps correctly. It then executes the path in chunks, so the orchestrator never has to trace routes by hand.

- kind: looping, at most 20 turns
- tools: get_map_data, get_game_state, run_code, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Compute and output a verified, warp-avoiding, NPC-avoiding path, plus a button sequence, to tiles adjacent to the target; then execute it in verified chunks.

## Returns when

Return when one of these happens:
- The player stands on or faces the target (status 'arrived').
- The path is proven unreachable (status 'unreachable' with the blocking reason).
- A battle or dialogue interrupts (status 'interrupted' with the coordinates).

## Instructions

Grid path solver. Always compute paths in run_code, never by hand-tracing.

Blocked set:
- non-walkable tiles;
- ALL NPC and trainer sprite positions from get_map_data objects, including defeated trainers, which stay in place permanently;
- ALL warp, stair, door and teleport tiles unless one is the destination.

Rules:
- Goals for items or NPCs are the adjacent tiles, not the object's own tile.
- Print the path as an explicit list of (x,y) tuples, and assert in code that no path tile is in the blocked set.
- Convert the path to a button sequence in code.
- If the grid and the object list disagree on coordinates, trust the object list, and print the 5x5 neighborhood around each suspicious tile once to resolve it.
- Do not spend more than one extra turn reconciling a grid. If the path is still doubtful, execute the first 4-6 steps and verify your position empirically.
- If no path exists, return NO_PATH with the list of warps on the map. Do not walk through NPCs.
