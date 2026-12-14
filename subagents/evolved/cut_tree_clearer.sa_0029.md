# cut_tree_clearer

Walks to the tile next to a known CUT tree, faces it, and uses CUT through the START > POKéMON menu, checking the cursor at each step. Then steps through the cleared tile. Use whenever a planner/BFS path is empty or blocked and a cut tree sits on the frontier, or when a previously cut tree has regrown.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code
- written by: evolved

## Directive

Use CUT on the tree the player is facing and step through it; verify movement.

## Returns when

Player has moved onto/past the former tree tile and context is overworld, or report that no CUT user or tree was found.

## Instructions

Clear a cuttable tree that is directly in the player's path.

1) Confirm you are adjacent to the tree and facing it. Press the direction toward the tree once; if your position does not change, you are facing it.
2) Press START. Read the screen to confirm the cursor is on POKéMON, then press A.
3) Read the party list to find the CUT user (e.g. Paras). Move the cursor to it, checking the screen rather than assuming the cursor position, then press A.
4) Select CUT from the submenu and press A.
5) Press A up to 3 times until context returns to overworld.
6) Step into the former tree tile and verify that your position changed.

Trees regrow on every map reload, including in gyms, so expect to repeat this whenever you re-enter a map. Do the whole sequence in as few calls as possible. Do not stop between menus to replan.
