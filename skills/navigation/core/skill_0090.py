"""spinner_maze_goto

Navigate spinner or arrow-tile mazes (Rocket Hideout B2F/B3F, Viridian Gym) to target (x,y). Runs a BFS that models arrow tiles as slides. A slide continues over arrows and floor and ends on a stop tile ('*'), a wall or an object. Plain steps are pressed in batches. Each move that triggers a slide is pressed alone, then the real position is read and stored as a learned transition. The skill re-plans after any mismatch. It returns early if the floor changes (warp/stairs), if the context leaves overworld (battle or dialogue), or if no progress is made. args: x, y, optional max_iters (default 40), stop_chars (default '*'), blocked_chars (default '#X'), arrows (char->[dx,dy] map), learned (list of [x,y,dir,ax,ay] from earlier runs).

effectiveness: high
"""
