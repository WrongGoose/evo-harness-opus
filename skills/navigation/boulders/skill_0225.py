"""reset_map_boulders_via_warp

Reset boulder puzzles by leaving through a warp and re-entering, because boulders reset on map change. args: exit_buttons (list of presses that step onto or through the warp from the current tile, e.g. ['LEFT'] at VR2F (0,8)), return_buttons (presses that step back in after the map changes). The routine verifies that the location changed and then returned. STRENGTH must be re-activated afterwards.

effectiveness: medium
"""
