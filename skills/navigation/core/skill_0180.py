"""bfs_goto_chunked_warps_ok

BFS from the current position to args x,y on the current map grid and walk the whole path in chunks of up to 10 presses, replanning after each chunk. Args: x, y, allow_warp (default true: the target may be a warp/door tile), max_chunks (default 12), final_press (optional extra button, e.g. 'DOWN' to step onto an exit pad). If a battle or dialogue interrupts, it presses B a few times and replans. Replaces the disposable per-chunk run_code path scripts used to exit Cinnabar Gym.

effectiveness: medium
"""
