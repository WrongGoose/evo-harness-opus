"""map_edge_exit_try_offsets

Leave the current map through an edge, e.g. Lavender's west edge to Route8. Args: direction (LEFT/RIGHT/UP/DOWN); optional max_offset (default 3). The player must already be standing on the edge. It presses the direction first. If the map doesn't change, it shifts along the edge by +1, -1, +2, -2, ... and retries. Returns the new location, or failure.

effectiveness: medium
"""
