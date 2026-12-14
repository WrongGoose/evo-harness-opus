"""nav_to_ledge_aware_flee

Ledge-aware nav with flee. If this fails on ledge-heavy routes (e.g. Route 22), use bfs_walk_ledge_aware_replan, which treats ledges as one-way downward jumps and replans per chunk.

effectiveness: medium
"""
