"""goto

Walk to tile (args x,y) on the current map using BFS over get_map_data grid; replans after every step. Clears dialogue with B, mashes A if a battle starts. The target tile is allowed even if non-walkable (doors/warps/stairs), so it can be used to walk into warps. Returns status arrived/warped/blocked/max_steps. Use this instead of skill_0001 for movement.

effectiveness: medium
"""
