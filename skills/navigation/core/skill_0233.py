"""bfs_goto_learn_failed_edges

BFS goto that learns failed edges. In VR2F, running a reachability-then-path check (REACH/PATH) was what broke a long stall of screen analysis. Prefer calling this immediately over manual tile reasoning when a move fails.

effectiveness: medium
"""
