"""mansion_secret_switch_toggle

Toggles a Pokemon Mansion secret switch (a statue). The player must stand next to it. It faces args['dir'] (default UP), presses A to read 'A secret switch!', A to choose YES at 'Press it?', then B,B to close 'Who wouldn't?'. All gates on that floor flip open or closed. Use it when mansion_nav_flee_replan returns unreachable because of a gate. Known B1F switches: (20,3) and (18,25); the 3F switch is reached by standing at (10,6) facing UP.

effectiveness: high
"""
