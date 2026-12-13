"""walk_to_warp_chunked

Walk to a target tile or warp (args x, y) using BFS, pressing at most `chunk` steps (default 12) per batch. Replans after every batch. Stops and returns status 'interrupted' if the position stops matching the plan, which usually means a wild battle, a trainer spotting the player, or dialogue. Handle the interruption with the battle or dialogue skills, then call this again with the same x, y. If the target is a warp it is stepped onto, which completes the map transition.

effectiveness: medium
"""
