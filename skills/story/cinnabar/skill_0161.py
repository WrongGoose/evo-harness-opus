"""mansion_statue_switch_press

Pokemon Mansion secret switch (statue). The switch only triggers when the player stands on the tile directly BELOW the statue and faces UP. Pressing from the side facing LEFT or RIGHT does nothing. This was confirmed at Mansion 1F statue (2,5), activated from (2,6). The skill walks greedily to (sx, sy+1) with battle fleeing, faces UP, presses A and confirms YES. Each press toggles the gates, so press only once per intent and then check that the target gate opened. Args: sx, sy (statue coords).

effectiveness: medium
"""
