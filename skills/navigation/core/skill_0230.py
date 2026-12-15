"""wall_press_probe

Physically tests suspected walls or gates. args: probes=[[x,y,'DIR'],...]. For each probe it walks to (x,y) with BFS and battle fleeing, presses DIR once, and records whether the player's coordinates changed. Use it when the model's reach count does not change after a switch or boulder action; the screen beats the model.

effectiveness: medium
"""
