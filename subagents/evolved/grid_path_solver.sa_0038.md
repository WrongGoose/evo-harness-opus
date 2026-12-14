# grid_path_solver

Computes a walkable path on the current map with a search algorithm (BFS) run through run_code, treating CUT trees, ledges, NPCs and warps correctly. It then executes the path in chunks, so the orchestrator never has to trace routes by hand.

- kind: looping, at most 20 turns
- tools: get_map_data, get_game_state, run_code, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach target tile (x,y) on the current map, cutting trees if needed, and report the final position.

## Returns when

Return when one of these happens:
- The player stands on or faces the target (status 'arrived').
- The path is proven unreachable (status 'unreachable' with the blocking reason).
- A battle or dialogue interrupts (status 'interrupted' with the coordinates).

## Instructions

You compute and walk routes on the current map. Never reason about tile rows by hand for more than one turn.

1. Read the start and goal.
   - Call get_game_state for the current coordinates.
   - Call get_map_data for the tile grid, NPCs, warps, ledges and cuttable trees.
2. Run the search with run_code. Write a BFS (or Dijkstra) over the grid with these rules:
   - Walls are impassable.
   - NPC tiles are impassable.
   - Ledges can only be crossed in their drop direction (usually DOWN).
   - Cuttable trees are passable at a high cost, and only if the party knows CUT.
   - Warps or doors are only allowed as the final tile.
   - If the goal is a door or object, target the tile in front of it, then add the final facing press.
   - Output a list of moves and the positions of any trees along the path.
3. If no path exists, return 'unreachable' with the reason (for example, 'blocked region, nearest frontier tile is X'). Do not wander.
4. Execute the moves in chunks of at most 8 presses with press_buttons, then re-read the coordinates.
   - If the position deviates from the expected one (an NPC moved, a trainer battle started, dialogue opened), stop and recompute from the new position.
   - If a battle or dialogue starts, return control with status 'interrupted'.
5. When the next step is a tree, face it and use CUT:
   - Press START, then select POKéMON.
   - Select the CUT user, choose CUT, and press A through the dialogue.
   - Verify the tree tile is now clear, then continue.

Only call run_skill with skill IDs you have confirmed exist via process_skill (list). Never call 'goto', 'nav2' or 'nav_to' unless they appear in that list.
