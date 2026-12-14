"""list_warps_json_safe

List warps on the current map with their BFS step distance from the player. All keys are strings, which avoids the 'keys must be str, not tuple' crash from step 2852. Use it on arrival at a new cave floor to pick the next ladder.

effectiveness: medium
"""
