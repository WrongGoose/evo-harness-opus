"""surf_walk_dir_auto_flee

While surfing (or walking), step N tiles in one direction, one press at a time. If a wild battle starts, it flees with A, DOWN, RIGHT, A, A and resumes. It stops when it reaches the step count or is blocked 3 times in a row. Args: direction (UP/DOWN/LEFT/RIGHT), steps (int). Returns final position, number of fled battles and whether it was blocked. If the flee fails, the game state is still battle, so the skill stops and returns in_battle=True; it does not handle trainer battles.

effectiveness: medium
"""
