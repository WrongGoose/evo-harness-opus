"""mansion_nav_flee_learn_blockers_loop

Full-auto loop for reaching a target (tx,ty), and also warp tiles. Each pass: BFS over get_map_data grid, walk up to 'chunk' steps, and re-read position after every step. A step that does not move the player marks that cell as blocked (closed gates, NPCs) and the path is replanned. Wild battles are fled with A, then DOWN, RIGHT, A for RUN, then A, A; dialogs are closed with A/B. Returns status 'arrived', 'warped', 'no_path' (with learned blockers, so you know a gate or switch is needed) or 'max_iters'. Args: tx, ty, optional blocked=[[x,y],...], chunk=6, max_iters=40. Use this instead of hand-written PATH CODE plus chunk presses.

effectiveness: high
"""
