"""enter_door_push

Enter a building door or map-edge gate whose tile nav_to does not land on exactly. Examples: Pokecenter door (9,29) where nav_to stopped at (10,30), and the Saffron south gate where the Route 6 gate needed extra presses. The skill walks toward the door tile with single steps, then repeatedly presses a push direction until the location changes. Args: x, y (door tile); dir (push direction, default 'UP').

effectiveness: medium
"""
