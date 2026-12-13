"""nav_to_resume_after_battle

BFS navigation to (x,y) that survives wild encounters. It re-plans one step at a time. If a battle starts (or map data has no grid), it presses A until it is back in the overworld, then continues. It stops on arrival or on map change (ladder/warp). Use it instead of nav_to in caves like Mt Moon, where nav_to crashes with "'grid'" when an encounter interrupts it. Args: x, y, optional max_steps.

effectiveness: medium
"""
