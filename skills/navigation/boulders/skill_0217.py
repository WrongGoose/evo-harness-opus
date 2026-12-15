"""boulder_push_verified_deadlock_check

Single STRENGTH push with a pre-push deadlock check and post-push verification. The player must stand adjacent to the boulder, facing dir. Before pushing, it computes the boulder's destination and refuses (returns refused=True) if the destination is a wall, or if it is a corner/dead-wall cell that is not the goal. A dead-wall cell is one where both perpendicular push-from cells are walls or warp tiles, which is what stranded the VR1F boulder at (9,16). It presses dir up to 3 times, then re-reads objects to confirm the boulder moved. args: dir, goal_x/goal_y (optional), force (bool), wall_chars (default '#').

effectiveness: medium
"""
