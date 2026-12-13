"""nav_to_robust

BFS-navigate to (x,y) on the current map, replanning after every 1-3 steps. Unlike nav_to, it does not crash when get_map_data lacks 'grid' (it presses A and retries). It auto-clears wild battles and dialogue by spamming A (TACKLE via remembered cursor). It marks tiles blocked when movement fails, and returns when the map changes (doors/edges). Args: x, y, optional max_iters (default 200). Use this on routes with grass, where random encounters broke nav_to.

effectiveness: medium
"""
