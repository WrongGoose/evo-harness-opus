"""bfs_walk_report_blockers

Walks to args x,y using BFS over get_map_data.
- Tiles holding objects/NPCs count as blocked, because beaten trainers still stand in place.
- Warp tiles are avoided unless args.allow_warps=True or the warp is the target.
- It replans after every chunk of moves.
- It always returns a status: 'arrived', 'NO_PATH', 'stuck', or 'interrupted'.
- On NO_PATH it lists the objects and warps that sit next to the reachable region. Those are the likely blockers; consider a warp pad or the elevator to get around them.
- Optional args: blocked (string of wall characters), allow_warps, max_iters.
- Use this instead of nav_to when nav_to returns an empty log.

effectiveness: medium
"""
