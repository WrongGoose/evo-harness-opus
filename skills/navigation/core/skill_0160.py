"""nav_to_learned_blockers_flee

Grid-tolerant navigation to (x,y). It never crashes if get_map_data lacks 'grid'. It seeds blocked tiles from the grid when one exists, BFS-plans, takes one step at a time and marks a tile blocked whenever a move fails. This handles closed gates and statues the map wrongly marks walkable. It avoids non-target warps, flees wild battles with DOWN,RIGHT,A then A, and clears dialogue with B. Args: x, y, optional max_steps (default 150). Use it instead of the broken nav_to that errors with 'grid'.

effectiveness: medium
"""
