# VR2F dead-end cluster near (21-23,12-14): verified failures (steps 9051-9100), do NOT retest

Verified by physical tests with STRENGTH activated each time:
- From (22,14), RIGHT into (23,14) is blocked. Pressing A while facing it does nothing.
- From (22,14), UP push into (22,13) fails.
- From (21,12), RIGHT push into (22,12) fails.
- From (21,12), UP fails; an NPC or wall is above.
The grid marks (22,12), (22,13) and (23,14) as WALLS, and none of them appear in the objects list. They are fixed rock or barrier tiles, not pushable boulders or a walkable switch. Rule: if a 'boulder' is not in the objects list, it is terrain, not a boulder.
The ladder at (25,14) cannot be reached from the west along row 14. Known working move: from (21,12), LEFT,DOWN,DOWN,RIGHT,RIGHT reaches (22,14).
NEXT: stop re-activating STRENGTH here and stop doing pixel/offset math. Approach the ladder from the north or east side, e.g. row 11 -> column 24 -> (24,13) -> (24,14) -> (25,14). Alternatively, find a real boulder (listed in objects) and the real floor switch elsewhere on 2F. If one route attempt fails, try a different region of the floor instead of re-analyzing this spot.
