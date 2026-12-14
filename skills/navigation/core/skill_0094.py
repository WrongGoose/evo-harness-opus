"""goto_chunked_replan

Walk to target (args x,y) on the current map using BFS over get_map_data grid. Executes at most `chunk` (default 6) steps, then re-reads the position and replans. This self-corrects ledge or obstacle mis-modelling (e.g. the Route 8 ledge at (21,8)). Stops when the target is reached, the map changes (warp or edge exit), the context leaves overworld (trainer, rival or wild battle) or after max_iters. Optional args.edge = 'RIGHT'/'LEFT'/'UP'/'DOWN' presses that direction a few times after arrival to walk off a map edge.

effectiveness: medium
"""
