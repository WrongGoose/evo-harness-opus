"""bfs_walk_chunked_warp_endpoints

Replaces the one-off run_code planners. Runs BFS on get_map_data grid from the player to (args['x'], args['y']) and walks in chunks of args['chunk'] steps (default 12). Warps are allowed as goal tiles but are never expanded through. After each chunk it re-reads the position. If the position stops matching the plan (trainer spotted you, battle, dialogue), it stops and returns status 'interrupted' so the caller can fight and then re-run it. Blocked characters default to '#X|TN~' and can be overridden with args['blocked'].

effectiveness: medium
"""
