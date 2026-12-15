"""bfs_goto_learn_failed_edges

Walk to args x,y (optional allow_warp_target=True, max_steps=80) one step at a time using BFS over get_map_data grid. Each failed step is stored as a blocked edge (not a blocked cell) and the path is replanned. Object/NPC tiles are avoided. Flees wild battles. Returns reached/unreachable plus the learned blocked edges. If it returns unreachable, change goal (e.g. solve the boulder switch first) instead of re-analysing the screen.

effectiveness: medium
"""
