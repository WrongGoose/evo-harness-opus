"""boulder_sokoban_solve_execute

BFS Sokoban solver over the live map, followed by execution. It treats boulders as pushable and supports directed blocked edges ([x1,y1,x2,y2] means moving from (x1,y1) to (x2,y2) fails, e.g. elevation). The goal is either a player target (args target=[x,y]) or a boulder on a switch (args boulder_goal=[x,y]). Boulders are taken from args['boulders'] or detected in the map objects. Pushes are re-pressed until the player actually moves. Wild battles are fled automatically and the puzzle is re-solved from the current state. Set execute=false to only get the plan and diagnostics (the reachable count, and whether the target is reachable without pushes). Use this instead of writing a new solver in run_code. If it returns NO SOLUTION, the cause is the model (the walkable chars or the boulder list), not the confirmed edges: print the grid rows near the gap and add the missing walkable chars via args['walkable'].

effectiveness: medium
"""
