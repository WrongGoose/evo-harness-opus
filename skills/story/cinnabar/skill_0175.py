"""mansion_press_switch_and_verify_gate

Presses a Pokemon Mansion secret switch exactly once, then checks whether a chosen gate cell opened. Walks to the tile (sx, sy+1), fleeing wild battles on the way; uses stand_x/stand_y and face if the switch must be pressed from another side. It then faces UP (or 'face'), presses A, answers YES and closes 'Who wouldn't?'. If check_x/check_y are given, it walks next to that gate cell and tries to step in, returning gate_open true or false. Notes: the switch flag is GLOBAL across all mansion floors, so opening a B1F gate can close a 1F gate. Never press twice blindly; verify the gate first. Args: sx, sy, optional stand_x, stand_y, face, check_x, check_y, check_from_x, check_from_y, check_dir.

effectiveness: medium
"""
