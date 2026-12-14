"""nav_to_avoid_warps_report_blockers

BFS pathfind from the current position to (x,y). Warp tiles are avoided unless they are the target, and NPC tiles ('N') are treated as walls. With adjacent=True, the target is the item or NPC tile itself and the skill stops next to it, facing it. If no path exists, it returns the NPC and warp tiles that block the route instead of walking. While walking, it moves in short chunks and stops on a map change (accidental warp), an entered battle or dialogue, or a blocked step. Use this instead of hand-tracing grids in Silph Co, Rocket Hideout and Saffron buildings with warp pads. Args: x, y, adjacent (bool), walkable (string of walkable grid chars, default '.GO,_ '), dry_run (bool).

effectiveness: medium
"""
