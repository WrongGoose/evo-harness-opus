"""plan_and_walk_chunked

Replaces the run_code-planner plus press_buttons-in-chunks-of-12 loop. Args: x, y (target tile); optional exit_dir (UP/DOWN/LEFT/RIGHT) to walk off a map edge or into a door after arriving; chunk (default 12); max_rounds (default 20); blocked (string of impassable grid chars). It re-plans after every chunk. It stops when the map changes, a battle or dialogue starts, or the target is reached. It marks a tile as blocked if movement stalls.

effectiveness: high
"""
