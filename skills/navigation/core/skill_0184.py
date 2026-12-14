"""spinner_gym_step_learn_goto

Navigate arrow/spinner tile mazes (Viridian Gym, Rocket Hideout) one step at a time. Before each step it runs BFS on the grid, avoiding walls, NPCs and learned hazard tiles. After each step it compares the actual position with the expected one. If the position did not change, it marks the tile as a wall or NPC. If you slid somewhere else, it marks the tile as a spinner and replans from the new position. It presses A through trainer battles and dialogue, and can talk to the target when adjacent. Returns the learned hazards, so pass result['learned_hazards'] back as args['hazards'] on the next call. Args: x, y, hazards=[[x,y],...], adjacent=False (stop next to the target and talk), max_steps=120.

effectiveness: medium
"""
