"""boulder_push_execute

Execute boulder pushes from a plan. Activate STRENGTH first (activate_strength_verified) and flee wild battles with flee_wild_battle. After each push, re-read the boulder positions from get_map_data objects instead of assuming them. If the floor becomes wedged, use boulder_floor_reset (exit warp and re-enter), which was verified to restore the VR1F boulders.

effectiveness: medium
"""
