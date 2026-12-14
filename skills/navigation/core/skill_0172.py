"""mansion_walk_flee_learn_gates

One-call walker for gate or switch puzzles such as Pokemon Mansion. It runs BFS on the map grid and walks the path in short chunks. It flees wild battles and resumes, and stops if a trainer battle cannot be fled. When a step does not move the player, it records that cell as blocked (for example a closed gate) and replans. Args: x, y (target); optional blocked=[[x,y],...], adjacent=True (stop next to the target and face it), max_iters (default 40). Returns a status, the final position, and the learned blockers. On status 'unreachable', toggle a switch and retry.

effectiveness: medium
"""
