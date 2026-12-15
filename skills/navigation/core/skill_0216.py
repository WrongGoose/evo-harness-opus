"""probe_walk_direction_flee

Physically test movement instead of trusting a grid/edge model. Presses one direction up to N times, one tile at a time, and records each position. Flees wild battles (DOWN, RIGHT, A, A) and resumes. Stops when the position stops changing and reports the blocking edge. Use this whenever PATH/SOKOBAN/REACH says NO PATH but the screen shows open floor, stairs or plateau steps; e.g. VR1F (5,10) walking DOWN reached (5,14) although the model said it was unreachable. args: dir (UP/DOWN/LEFT/RIGHT), n (default 4).

effectiveness: high
"""
