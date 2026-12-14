"""surf_line_flee_wild

Surf or walk in a single direction (args direction, default 'UP') until a target coordinate is reached (args target: the y value for UP/DOWN or the x value for LEFT/RIGHT), the map changes, or progress stalls. It presses up to 10 per chunk. When a wild battle starts it flees: A to dismiss, then DOWN, RIGHT, A to pick RUN, then A, A to clear the text. It stops and reports if a trainer battle (no RUN escape) persists. Built for the Route21 surf north from Cinnabar toward Pallet.

effectiveness: medium
"""
