"""cave_goto_flee_learn_edges_persist

Walks to (x,y) in caves like Victory Road using BFS on get_map_data grid. Steps one tile at a time. A failed move is recorded as a directed EDGE, not a wall cell. Wild battles are fled automatically with DOWN,RIGHT,A + A's, then it replans. Stops and returns on a trainer battle or dialogue. Args: x, y, failed_edges (list of [fx,fy,tx,ty] from a previous call; pass result['failed_edges'] back in), max_steps (default 120), blocked_chars (optional string). Use this instead of a run_code PATH plus press loop.

effectiveness: medium
"""
