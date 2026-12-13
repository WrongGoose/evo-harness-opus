"""cross_map_edge

After nav_to brings you to a door mat or a map edge tile (e.g. lab exit (5,11), Pallet north edge (10,0), Route 1 north edge (10,0)), this presses the given direction until the map changes. args: {'direction': 'UP'|'DOWN'|'LEFT'|'RIGHT', 'max_presses': 4}. It returns the new location and position.

effectiveness: medium
"""
