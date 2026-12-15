"""cave_goto_learn_edges_autoflee

Use one call instead of PATH/REACH run_code plus manual press chunks. mode='reach' returns the reachable warps and cells without moving. mode='goto' (default) walks via BFS one press at a time to args x,y. A failed move (pressed twice, no movement) is recorded as a blocked edge and the route is replanned. Wild battles are fled automatically. The skill stops on a location change (warp) or on arrival. Pass the returned 'edges' back as args['edges'] on the next call so you never re-learn cliff edges. Args: x, y, mode, edges=[[x1,y1,x2,y2],...], floor (walkable chars, default '.~D*IN'), allow_warps (default False, the target warp is always allowed), max_steps (default 60).

effectiveness: high
"""
