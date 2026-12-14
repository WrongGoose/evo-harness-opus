"""overworld_use_cut_on_tree

Uses CUT from the party menu on a tree adjacent to the player. Steps: face the tree, press START, move the start-menu cursor to POKEMON, open it, pick the party slot of the CUT user, choose CUT (field moves are listed first in the submenu), clear the text, then step forward to check the tree is gone. Look at the start menu first, because the cursor keeps its last position. If it is on RED, the default ['UP','UP'] is correct. If it is already on POKEMON, pass start_menu_moves=[]. A plain A press on a tree does nothing in Gen 1. Args: direction (the way the tree is), party_slot (0-based index), start_menu_moves (list), step_after (bool, default True).

effectiveness: medium
"""
