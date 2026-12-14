"""nav_bfs_edge_learn_flee

Walks with BFS to (x,y) one step at a time. If a step does not change position and no battle starts, it records a DIRECTIONAL edge block (from->to), not a blocked cell, then replans. This fits elevation and ledge edges such as Victory Road plateaus. Wild battles are fled automatically (DOWN,RIGHT,A then A until back in the overworld), then the walk resumes. Pass learned edges back through args['blocked_edges'] as [[fx,fy,tx,ty],...]. Optional args: blocked_cells, walkable chars, max_steps.

effectiveness: medium
"""
