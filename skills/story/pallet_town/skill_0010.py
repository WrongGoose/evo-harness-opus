"""heal_at_mom

Free, unlimited full-party heal in Pallet Town. Verified at step 197: HP went from 13/23 to 23/23. Route: run nav_to to Red's house door at Pallet (5,5), which warps you to RedsHouse1f (2,7). Then run nav_to to (5,5), the tile below Mom at (5,4). Then run face_and_talk with dir UP. This skill handles only the final in-house part: it assumes you are in RedsHouse1f at (5,5), presses UP and A, and advances the dialogue until it closes.

effectiveness: medium
"""
