# Viridian Gym spinner/arrow tiles + Giovanni position (observed ~step 7651-7700)

Giovanni stands at (2,1). Talk to him from (2,2) facing UP, or from (3,1) facing LEFT. The arrow/spinner tiles do NOT appear in the pathfinder grid, so nav/path code will route straight over them.

Observed pushes:
- (16,10) and (16,11) push DOWN back to (16,12).
- Row 2 around x=11-16 pushes RIGHT. Stepping down from (11,1) then left ended at (17,2).
- Arrows also appear near (13-14,16-17) close to the entrance.

A Blackbelt at (10,1) was beaten (team: Machoke, Machop, Machoke; BUBBLEBEAM worked). He stays a solid wall, so row 1 west of x=11 is blocked. Approach the west side from the south instead (around column 10, y>=3-5).

Method: move in chunks of 1-3 steps. Re-read the coordinates after each chunk and add any tile that slid you to the blocked list. Do NOT spend turns on screenshot pixel math. If a turn yields nothing, just press a short move and observe the result.
