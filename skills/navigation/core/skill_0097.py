"""bfs_walk_to_tile_stop_on_interrupt

Plans a BFS path on get_map_data grid to (x,y) and walks it one step at a time. It replans when a step is blocked, for example by an NPC. It returns status 'arrived', 'warped' (location changed, e.g. took stairs), 'interrupted' (battle or dialogue started, so hand off to a battle or dialogue skill and then rerun), or 'no_path'. Built for multi-floor dungeons like Pokemon Tower, where channelers and wild Gastly interrupt walks. Args: x, y, max_steps (default 80), blocked (string of non-walkable grid chars, default '#XNIT~|B').

effectiveness: medium
"""
