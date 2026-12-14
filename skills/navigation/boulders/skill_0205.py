"""floor_reset_exit_reenter

Resets a boulder floor (for example Victory Road 1F) by walking to an exit warp and stepping off the map, then stepping back in. Wild battles are fled along the way. args: exit_x, exit_y (warp tile on this floor, e.g. 8,17 on VR1F), out_dir (direction that leaves the map, default DOWN), back_dir (direction that re-enters, default UP), blocked_edges (optional). Confirmed on VR1F: boulders return to (5,15), (14,2) and (2,10).

effectiveness: medium
"""
