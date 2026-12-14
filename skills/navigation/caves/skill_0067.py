"""dark_cave_walk_to_warp_with_trainers

Repeatedly walks toward target (args x,y) inside a dark cave such as Rock Tunnel, handling trainer battles automatically with the configured move slot. It returns as soon as the map changes (ladder or exit taken), or on low HP or no path. Example: Rock Tunnel 1F (15,3) to the B1F ladder at (37,3) using BITE slot 0 with BUBBLEBEAM fallback.

effectiveness: medium
"""
