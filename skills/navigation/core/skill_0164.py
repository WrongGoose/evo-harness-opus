"""nav_to_dynamic_gates_flee_press

BFS walk to (x,y) on the current map. Optional args: block=[[x,y],...] for extra blocked cells such as Mansion gates; allow_warps=False to avoid stepping on warps that are not the target; face='UP'|'DOWN'|'LEFT'|'RIGHT' with press_a=True to press a switch or talk on arrival. Wild battles are fled automatically (RUN). If a step does not move the player, that cell is treated as blocked (a closed gate), added to the block list, and the route is replanned. Ends early on map change. Use it instead of writing PATH CODE plus press_buttons chunks. Returns the learned blocked cells so they can be passed to the next call.

effectiveness: high
"""
