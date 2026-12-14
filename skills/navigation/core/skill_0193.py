"""directional_travel_flee_wild

Moves the player repeatedly in one direction (UP/DOWN/LEFT/RIGHT) for long straight surf or walk legs, such as Route 21 or the Seafoam water routes. Wild battles are escaped with the inputs A, DOWN,RIGHT,A (RUN), A,A. The loop stops when the map changes, when the target coordinate along the axis is reached, or after 3 presses in a row with no movement. Arguments: direction (required), max_steps (default 40), target (optional int for the x or y value to stop at). Returns the final location, final position and the number of wild battles fled.

effectiveness: high
"""
