"""silph_co_pad_routing_card_key

Silph Co routing knowledge.

Getting to the CARD KEY (5F, ball at (21,16)):
- The row-16 pocket on 5F cannot be reached on foot from the elevator side. A beaten Rocket at (28,4) permanently blocks column 28.
- Route that works: from 5F, nav_to (20,1) and press UP into the elevator. Walk to the panel at (3,1), face UP, press A, select 9F, then exit.
- On 9F, nav_to (17,16) and press UP onto the pad at (17,15). You land on 5F at (9,15).
- From there, nav_to (20,16), face RIGHT, press A.
- If the ball is missing from the objects list, the key was already collected. Do not scroll the bag item by item; just try a locked door ('G' tile, e.g. 5F (15,10)).

General rules:
- If nav_to returns an empty log, assume a stationary NPC blocks the path and look for a warp pad.
- Region scans that count warps as passable give false 'reachable' results.

effectiveness: high
"""
