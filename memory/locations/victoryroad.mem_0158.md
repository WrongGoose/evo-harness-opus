# VR2F physical test results (steps 8951-9000) - do NOT repeat

VERIFIED by physical tests, so do not re-run the solver for these:
(1) Arrival point is (0,8), the ladder from VR1F. STRENGTH was activated from the party menu: BLASTOISE -> A -> DOWN -> A, then close the dialog.
(2) The boulder that started at (4,14) can be pushed freely along row 14 (tested at x=5, x=6, and back), down to (3,16), and left onto (1,16). With the boulder on (1,16), REACH stayed at 71 and nothing visibly opened. Either (1,16) is not a switch or it opens nothing nearby.
(3) Walking RIGHT from x=7 is blocked by a wall at x=8 for rows 11-15, even with the boulder on (1,16).
(4) Pushing the (5,5) boulder up into the gap toward (5,4)/(5,3) is expected to wedge it. A push RIGHT is blocked by the wall at (6,5).
(5) Sokoban search toward (23,7) and (1,1) found NO solution on any floor setting, including relaxed ones. The grid model is unreliable, so stop rerunning it.
(6) Wild Geodude, Onix and Zubat show up often; RUN works (DOWN, RIGHT, A).
NEXT: stop computing. Either (a) walk every edge of the reachable 2F region and press A/move into dead ends, or (b) go back down the (0,8) ladder and use a DIFFERENT VR1F ladder or exit, which may lead to another part of 2F.
