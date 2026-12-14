"""boulder_push_execute

Pushes one boulder in one direction. Args: bx, by (boulder position) and dir (UP/DOWN/LEFT/RIGHT). The skill BFS-walks to the stand cell (bx-dx, by-dy) in chunks of 6 steps, replanning as it goes. It flees wild battles with DOWN,RIGHT,A and dismisses dialogue on the way. Then it presses dir up to 3 times and checks the map objects to confirm the boulder reached the destination. If the push fails with reason 'not moved', activate STRENGTH with strength_activate_field_move. Pick pushes from boulder_push_planner and avoid any push it marks dead_corner.

effectiveness: medium
"""
