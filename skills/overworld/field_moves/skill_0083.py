"""overworld_use_cut

Use CUT on the tree the player is facing. Precondition: the player stands adjacent to and facing the tree, in overworld. Sequence: START, DOWN (POKéDEX → POKéMON, assuming the cursor starts on POKéDEX), A, DOWN x slot (args.slot = 0-based party index of the CUT user, e.g. Paras), A (opens the submenu, with field moves listed first), A (CUT), then A/B to clear the text. This worked at Celadon City (35,31→tree 35,32) and in Celadon Gym (5,8→tree 5,7). If the START cursor is not on POKéDEX, pass args.menu_down accordingly.

effectiveness: high
"""
