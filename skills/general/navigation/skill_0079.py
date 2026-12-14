"""goto_target_handle_battles

Walk to absolute map coordinates. Args: x, y (game coords), optional max_steps (default 60) and blocked (string of blocked tile chars). Each cycle it re-plans a BFS path on get_map_data grid[y][x], walks up to 4 steps, and marks any tile it fails to enter as blocked. Battles and dialogue are handled automatically: trainer text is cleared with A and battles are fought with A spam (FIGHT, then move slot 1), answering NO to switch prompts via DOWN,A. Returns 'reached', 'battle_unresolved' or 'no_path'. IMPORTANT: call this skill by its assigned skill_XXXX ID only. Skills named 'goto' and 'nav2' do not exist, and calling them wastes steps. Alternatives if this skill fails: skill_0077 (plan_walk_to_target_flee_wild), skill_0065 (walk_to_target_handle_battles), skill_0005 (nav_to_robust).

effectiveness: medium
"""
