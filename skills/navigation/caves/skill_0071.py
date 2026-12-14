"""walk_to_warp_replan_flee_hp_guard

BFS from the current position to target (args x,y) on the current map. Walks in chunks (args chunk, default 8) and re-plans after every step batch or battle. Wild battles are fled automatically, retrying through 'Can't escape' and answering 'Use next POKéMON?' with NO. Trainer battles are mashed through with A. Stops early with status 'low_hp' if the lead's HP fraction drops below args min_hp_frac (default 0.3), if it can parse HP. Replaces ad-hoc run_code planners in Rock Tunnel and similar caves.

effectiveness: medium
"""
