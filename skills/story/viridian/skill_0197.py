"""route22_viridian_heal_roundtrip

A proven walking route between the Route 22 east edge and the Viridian Pokémon Center door, used after the Route 22 rival fight. Route22 (39,9), RIGHT → Viridian (0,17). Then RIGHT×10 to (10,17), continue to (19,18), RIGHT×2 + DOWN×8 to (21,26), RIGHT×2 + UP to enter the Center door at (23,25). Return trip: from (23,26) go to (21,18), LEFT×5, UP, LEFT×4 to (12,17), LEFT×10 to (2,17), LEFT×3 → Route22 (39,9). Pass direction='to_center' or 'to_route22'. Path validation is done by checking position after each leg.

effectiveness: medium
"""
