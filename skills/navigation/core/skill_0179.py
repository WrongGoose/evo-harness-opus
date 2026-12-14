"""bfs_walk_extra_blocked

Plans a BFS path on get_map_data's grid to args x,y, treating args 'blocked' ([[x,y],...]) as walls. Use this for invisible or closed gates such as the Cinnabar Gym quiz gates, or for NPC tiles. Walks one step at a time and replans each step. It stops if a dialog or battle starts, or if it is blocked 3 times. Wall characters are set by args 'wall_chars' (default '#XWNT@^'). Replaces ad-hoc run_code path scripts.

effectiveness: medium
"""
