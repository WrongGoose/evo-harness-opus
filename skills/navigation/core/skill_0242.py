"""walk_moves_verified_flee

Walks a list of directions (args['moves'], e.g. ['RIGHT','DOWN','DOWN']) one tile at a time and checks after each press that the position changed. If a wild battle starts it flees with the DOWN,RIGHT,A run loop and retries the same step, so the path is not miscounted. If the position stays unchanged outside battle (a wall, boulder, or NPC), it stops and reports the blocked step instead of pressing blindly. It also stops early when the location changes, i.e. a warp was taken. Use it for the short hand-computed paths in Victory Road.

effectiveness: medium
"""
