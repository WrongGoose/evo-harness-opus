"""nav_to_grid_safe

Replacement for the broken `nav_to` skill, which raises KeyError 'grid'. Args: x, y, optional max_steps (default 120). Reads `get_map_data()` defensively, looking for the grid under the keys grid, map, tiles or collision. If a grid exists, it runs BFS and walks in chunks of up to 6 steps, replanning after each chunk. If no grid exists or BFS finds no path, it falls back to greedy stepping and remembers blocked directions. It flees wild battles via DOWN, RIGHT, A and stops when the map changes (warp taken). Returns pos, location and a log explaining why it stopped.

effectiveness: medium
"""
