"""cross_map_edge_verified

Cross to the adjacent route through a map edge (direction UP/DOWN/LEFT/RIGHT). BFS treats NPC objects as walls and lists all walkable tiles on that edge, nearest first. The skill walks to each one and presses the direction twice, then checks that the location name changed. If it did not (e.g. a fence on the neighbour map, as on Route14 (19,12)), that tile is marked failed and the next one is tried. If a battle or dialogue starts, the skill stops and returns status 'interrupted'; finish the battle and re-run. Args: direction, optional walkable (string of walkable grid chars, default '.G,gP'), max_tries.

effectiveness: medium
"""
