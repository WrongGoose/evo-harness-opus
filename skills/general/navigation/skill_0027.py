"""nav_to_battle_safe

BFS navigation to (x,y) that survives wild battles: whenever get_map_data has no 'grid', it presses A until the battle ends and then re-plans. It avoids stepping on warp tiles unless the warp is the target, which prevents falling down Mt Moon ladders by accident. Fixes the 'grid' KeyError seen with nav_to. Args: x, y, optional battle_slot (default 1; use 4 for Water Gun).

effectiveness: medium
"""
