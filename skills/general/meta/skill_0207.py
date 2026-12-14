"""failed_move_is_edge_not_cell

Rule: when a direction press fails to move you on an elevated cave floor (Victory Road plateaus or stairs), the block is the directional EDGE from->to, not the target cell. Never add the target cell to blocked_cells: the cell is often reachable from another side, and banning it makes every solver return NO SOLUTION (this caused a 50-step loop on VR1F at (5,8) and (7,8)). Record [fx,fy,tx,ty] in blocked_edges and use nav_bfs_edge_learn_flee / sokoban_plan_edge_aware. Run at most 2 solver calls before acting. If both give no solution, run floor_reset_exit_reenter once, then walk using the edge learner.

effectiveness: high
"""
