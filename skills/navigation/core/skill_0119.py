"""greedy_step_walk_ledge_tolerant

Fallback walker for when path planners return 'no path' because of one-way ledges (e.g. Route 19 north end, south Fuchsia ledges). It moves one tile at a time toward args x,y and prefers the larger axis. When a step is blocked it tries the other axis and then sidesteps. It stops when the target is reached, when the map changes (stop_on_map_change, default true), or when dialogue or battle begins (e.g. a trainer spots you). Args: x, y, max_steps (default 40).

effectiveness: medium
"""
