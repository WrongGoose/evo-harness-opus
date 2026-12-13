"""nav_to_cave_safe

Navigate to (x,y) on maps where built-in nav_to crashes with the error "'grid'" (e.g. Mt Moon 1F/B1F/B2F). Runs BFS if get_map_data has a grid; otherwise walks greedily toward the target, sidesteps when blocked and avoids revisiting tiles. Stops on arrival, map change, or a battle/dialogue interrupt. Args: x, y, max_steps (default 80).

effectiveness: medium
"""
