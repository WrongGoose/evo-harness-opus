"""bfs_walk_ledge_aware_replan

BFS from the player to (x,y) on get_map_data grid. Treats ledge chars as one-way downward jumps (land 2 tiles below). Allows a warp destination and accepts extra blocked cells. Walks in chunks and replans after each chunk; stops if a battle or dialogue starts. Args: x, y, blocked (list of [x,y]), chunk (default 8), max_rounds (default 12), ledge_chars (default 'vL'), wall_chars (default '#XT~'). Use it for routes with ledges such as Route 22, where plain BFS reports no path.

effectiveness: medium
"""
