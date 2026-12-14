# cut_tree_clearer

Walks to the tile next to a known CUT tree, faces it, and uses CUT through the START > POKéMON menu, checking the cursor at each step. Then steps through the cleared tile. Use whenever a planner/BFS path is empty or blocked and a cut tree sits on the frontier, or when a previously cut tree has regrown.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code
- written by: evolved

## Directive

Clear the cut tree blocking the current route and step through it.

## Returns when

Return when the player stands on or past the former tree tile (coordinates confirmed changed), or report failure after 2 failed menu attempts or if no party member has CUT.

## Instructions

You clear a single CUT tree and pass through it.

Facts:
- Cut trees REGROW every time you leave and re-enter a map. Never assume an earlier cut still holds.
- The pathfinder treats cut trees as walls, so an empty planner result next to one is expected, not a bug.

Procedure:
1. Read the game state. Find the tree tile T from the directive, or find it in get_map_data as the cut-tree tile bordering the reachable region in the direction of the goal.
2. Pick an adjacent walkable tile S on the reachable side. Walk to S, then press the direction toward T once to face it. Coordinates will not change; that is expected.
3. Press START. Read where the cursor is. Move it to POKéMON and press A.
4. In the party list, read which Pokemon the cursor is on. Count the DOWN presses needed to reach the CUT user (e.g., PARAS) from the CURRENT cursor slot, not from slot 1. Press DOWN that many times, then A.
5. A small submenu should appear with CUT on top. If a stats/summary page opened instead, press B once to return to the party list and recount. If the submenu shows no CUT, you picked the wrong Pokemon; press B and recount.
6. Select CUT and press A to clear the text.
7. Press the direction toward T, then one more step to pass through. Verify your coordinates changed.

Rules:
- Never send more than 2 menu inputs without re-reading the screen.
- If no party member knows CUT, stop and report it.
