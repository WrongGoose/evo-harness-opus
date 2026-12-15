"""boulder_push_dir_flee_verify

Pushes a boulder in a direction N times from an already-adjacent stand tile. Behaviour: flees wild battles automatically, then re-presses. Verifies each push by diffing map objects, since a successful push moves the boulder but NOT the player. After a successful push it steps into the vacated cell so the next push can follow. It stops and reports if objects do not change after 3 tries (blocked, or STRENGTH not active). Args: dir ('UP'/'DOWN'/'LEFT'/'RIGHT'), count (default 1).

effectiveness: medium
"""
