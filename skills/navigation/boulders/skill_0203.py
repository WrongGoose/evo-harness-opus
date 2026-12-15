"""boulder_push_execute

Boulder push execution. Before each push, check for deadlock: a wall ahead plus a wall or warp on both perpendicular sides of the destination means the boulder will be stuck, as at VR1F (9,16). Prefer boulder_push_verified_deadlock_check.

effectiveness: medium
"""
