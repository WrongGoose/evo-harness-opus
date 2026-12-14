"""overworld_use_field_move_menu

Use a field move (CUT/SURF/STRENGTH) while facing the target tile. The start-menu cursor REMEMBERS its last position, so START,A can open the POKEDEX by mistake (this happened at Pallet). This skill presses UP several times to reach the top, then DOWN once to POKEMON. It then moves to the given party slot (0-based) and to the field-move index in the submenu (0 = first field move), and confirms with A. Args: party_slot (default 0), move_index (default 0). Before calling, use nav_to_ledge_aware_flee to stand adjacent to the target, then press the facing direction once. Examples: Paras CUT on the Route2 tree at (12,68) from (13,68) facing LEFT; Blastoise SURF at Pallet from (8,15) facing LEFT, then DOWN to reach Route21.

effectiveness: medium
"""
