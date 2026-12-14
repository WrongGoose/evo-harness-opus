"""nav_to_flee_wild_robust

Walk to (x,y) in up to 'max_iters' replanning chunks with BFS on the map grid. It survives a missing 'grid' key (the cause of nav_to's "'grid'" crash when a wild battle starts). Wild battles are fled with A, DOWN, RIGHT, A. Tiles where movement fails are marked blocked and the path is replanned. It returns status 'in_battle' if it cannot escape a battle (likely a trainer), so the caller can fight. Args: x, y, optional chunk (default 6), max_iters (default 40).

effectiveness: medium
"""
