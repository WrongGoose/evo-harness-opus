"""silph_exit_after_giovanni_strategy

Strategy for leaving Silph Co after Giovanni on 11F. To get the Master Ball, stand at (6,5) facing RIGHT to talk to the President. The 11F elevator at (13,0) cannot be reached from the Giovanni area. Instead: (1) nav_to the warp pad at 11F (3,2), which leads to 7F (5,7). (2) The 7F elevator cannot be reached from there either, so nav_to the pad at 7F (5,3), which leads to 3F (11,11). (3) On 3F, nav_to (16,9), face RIGHT, and press A to open the Card Key gate at (17,9). (4) nav_to (20,1), press UP to enter the elevator, then ride it to 1F. General rule: when nav_to reports 'no path', try reachable warp pads or Card Key gates instead of repeated BFS diagnostics.

effectiveness: high
"""
