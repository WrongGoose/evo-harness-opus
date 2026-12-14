"""nav_tile_bfs_flee_learn_blockers

Walks to (x,y) one tile at a time using BFS on get_map_data grid. It auto-flees wild battles (A, DOWN+RIGHT to RUN, A), then replans from the current position. A cell is marked blocked and the route replanned when a step fails twice; this covers closed mansion gates, NPCs and item balls. Args: x, y, blocked (optional list of [x,y]), walkable (optional string of grid chars; defaults to all chars except '#'), max_steps. Returns status reached/stuck/trainer_battle plus the learned blockers. Use it instead of hand-written PATH CODE chunks.

effectiveness: medium
"""
