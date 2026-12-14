"""mansion_press_secret_switch

Presses a Pokemon Mansion secret-switch statue. Args: face_dir (direction to face the statue, default UP) and times (default 1). The player must already stand next to the statue; use nav_tile_bfs_flee_learn_blockers to get there. Each press TOGGLES the gate set, so pressing twice restores the original state. Do NOT re-press just because one gate is still closed, because closed gates elsewhere are expected after a toggle. Instead, replan with the closed cells marked blocked. If no route exists, press exactly once more.

effectiveness: medium
"""
