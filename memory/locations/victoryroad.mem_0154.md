# VR1F boulder push results (steps 8563-8600, verified)

Verified facts on VR1F:
- Plateau to lower floor: walking DOWN from (5,10) reaches (5,14), so (5,13) is passable (stairs). The grid model wrongly says NO PATH here, so trust physical tests.
- Boulder starting at (5,15): pushed DOWN to (5,16), then RIGHT along row 16 to (9,16).
- At (9,16) the boulder is WEDGED: (10,16) is a wall, and pushing it up or down requires standing on warp tiles (8,17)/(9,17). Do NOT push it to (9,16) again.
- Side effect: with the boulder out of row 16, the player can walk to the right region around (17,11)-(17,13). Row 10 is wall across x=13-19.
- Switch location (17,13) is UNVERIFIED (from recall, not from the screen).
Next: walk to the right region and visually look for the floor switch. If the boulder is needed, exit and re-enter VR1F to reset the boulders (see mem_0151), then try a different push order. Do not run the SOKOBAN/DIAG solver again.
