"""walk_to_target_handle_battles

Plans a BFS path on get_map_data grid to (args x,y), or to the nearest warp if args['warp']=True, then walks in chunks of 4 steps, re-checking state after each chunk. If dialogue appears it presses A to advance. If a battle starts it returns status='battle' so the caller can run trainer_battle_slot_loop_disable_aware, then re-run this skill. Returns status 'arrived', 'map_changed', 'battle', 'no_path' or 'stuck'. Use instead of disposable run_code planners, e.g. Route 10 to the Rock Tunnel entrance, or Rock Tunnel ladders.

effectiveness: medium
"""
