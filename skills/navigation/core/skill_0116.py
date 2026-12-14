"""nav_to_battle_resilient

Replacement for nav_to when battles interrupt walking, such as the "'grid'" KeyError in the Safari Zone or tall grass. It runs a BFS on get_map_data()['grid'] and walks in chunks. If the grid is missing or the context is battle, it flees using the bottom-right RUN slot and replans. It returns 'no path' with the current region size so the caller knows to use a different warp or entrance. Args: x, y, optional blocked (string of blocked characters), chunk, and max_iters.

effectiveness: medium
"""
