"""anti_stall_commit_rule

Anti-stall: if location is unchanged for 5 or more steps with repeated run_code, stop re-planning. Call one saved skill (nav_bfs_edge_learn_flee or floor_reset_exit_reenter) and act on its result.

effectiveness: medium
"""
