"""sokoban_plan_edge_aware

BFS over states of (player, boulder set) that respects directional edge blocks [[fx,fy,tx,ty],...]. Edge blocks apply to both player moves and boulder pushes. Goal is either a player target (args x,y) or a boulder onto a switch (args bgoal=[x,y]). Returns the button list. It does not execute anything, so run the plan with boulder_push_execute (skill_0203) or by pressing the buttons. Use this instead of re-writing the Sokoban solver in run_code. If it returns no_solution, the problem is the edge or cell model, not the boulders: re-check with nav_bfs_edge_learn_flee rather than banning cells.

effectiveness: medium
"""
