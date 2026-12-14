"""gen1_defeated_trainer_and_warp_pad_rules

Knowledge for Silph Co, Saffron and similar buildings. (1) Beaten trainers in Gen 1 never move off their tile. If one stands in a 1-wide corridor, that corridor stays blocked, so look for another route, usually a warp pad or a different staircase. (2) Pressing A while facing a beaten trainer only replays their post-battle line. Close it with B once and stop talking to them. (3) Silph Co warp pads link floors: 5F (27,3) goes to the 7F pocket at (21,15), and 5F (9,15) goes to 9F. The generic nav_to treats pads as walkable and can teleport you by accident. Use nav_to_avoid_warps_report_blockers, or step off and back onto the pad to return. (4) Don't spend more than 2 steps hand-tracing ASCII grids. Run a pathfinder with dry_run and act on the blockers it lists. (5) The Card Key is on Silph 5F around (21,16) or (19,15). If the direct corridor is blocked, reach it from row 14 or row 16 by entering through other floors' pads.

effectiveness: medium
"""
