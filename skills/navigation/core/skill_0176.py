"""nav_bfs_blocked_flee_replan_loop

One call replaces the run_code path + press chunk + manual flee loop. Moves the player to (x,y) with BFS on get_map_data grid. Args: x, y, blocked (list of [x,y]), allow_warps (default True), max_steps (default 150), walkable (string of walkable chars). Walks one step at a time and auto-flees wild battles (A, then DOWN+RIGHT+A for RUN, then A to close). A step that doesn't move the player marks that cell blocked and triggers a replan (handles closed Mansion gates). Returns the final position, the learned blocked cells and a log; pass learned_blocked back in as blocked on the next call. Built for Pokemon Mansion but works on any map.

effectiveness: medium
"""
