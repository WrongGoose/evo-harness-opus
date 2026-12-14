"""walk_to_target_auto_flee

BFS to args x,y on the current map. Walks in chunks and replans after every chunk. Wild battles are fled automatically: A to clear the intro, DOWN,RIGHT,A to select RUN, A to close the text. Stops and returns when it arrives, when the map changes (a warp was taken), or when a battle cannot be fled (trainer). Replaces the manual run_code planner, press first12, flee, replan loop. Args: x, y, chunk (default 12), max_iters (default 40), blocked (optional string of extra blocked grid chars).

effectiveness: high
"""
