"""nav_to_avoid_warps_report_blockers

Navigate while avoiding warps and report blockers. Prefer this (or bfs_walk_report_blockers) over nav_to whenever nav_to returns an empty log without moving. That pattern usually means a stationary, already-beaten trainer blocks the corridor.

effectiveness: medium
"""
