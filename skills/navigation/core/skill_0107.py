"""plan_walk_edge_npc_aware

BFS from the player to a target tile (args.x, args.y) or to a map edge (args.edge = north/south/east/west, optional ymin/ymax/xmin/xmax). NPC objects are treated as walls. If the destination is reachable, it walks the path in chunks. If not, it reruns BFS ignoring NPCs to name the blocking NPC tile(s), and lists the edges reachable from the current position. Use this instead of pasting a planner into run_code, especially when a beaten trainer blocks a corridor.

effectiveness: medium
"""
