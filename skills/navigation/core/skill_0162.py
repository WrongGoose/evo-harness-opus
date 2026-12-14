"""nav_to_blocked_cells_flee_replan

BFS-walk to args x,y on the current map. args['blocked'] is a list of [x,y] tiles to treat as walls, such as closed Mansion gates seen on screen. Moves in chunks of up to args.get('chunk',6) steps and replans from the live position after each chunk. If a step does not move the player, that tile is added to the learned blockers. Wild battles are fled automatically. Returns status, final position, learned blockers and a battle count. Replaces hand-rolled run_code path scripts plus manual 8-move chunking.

effectiveness: medium
"""
