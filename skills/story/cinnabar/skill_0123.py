"""route20_east_to_west_surf_route

Knowledge note: Route 20 east half to west half (toward Cinnabar) without going through Seafoam Islands. The walls at x=62 (rows 9-16) and x=56-62 (row 6) block direct westward surfing on rows 6-16. Working route: (1) Surf up to row 4 and go west to the shore at x=62. (2) Walk on the land at rows 2-5, x=52-62, then nav_to (46,6) via (52,5) and (52,6). (3) Face LEFT and Surf onto (45,6). (4) Go down the x=44 channel (a swimmer stands at (45,10), so stay on x=44) to row 13 or 14. (5) Surf west along rows 13-15, which are open water from x=0 to 61. Strength is not needed and there is no need to detour back to Pallet/Route 21. Do not re-analyze the map rows; follow this route and flee Tentacool encounters with surf_walk_dir_auto_flee.

effectiveness: high
"""
