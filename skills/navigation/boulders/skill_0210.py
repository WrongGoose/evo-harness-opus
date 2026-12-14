"""boulder_floor_reset

Resets all boulders on a puzzle floor (verified on VictoryRoad1F) by exiting through the entrance warp and stepping straight back in.
- Args: exit_x, exit_y (warp tile, e.g. 8,17 on VR1F), out_dir (direction that leaves, e.g. 'DOWN') and in_dir (direction to re-enter, e.g. 'UP').
- The player must already be standing on or adjacent to the exit warp; reach it with a nav skill first.
- STRENGTH must be re-activated after re-entry.

effectiveness: medium
"""
