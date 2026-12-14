"""boulder_push_planner

Lists every legal STRENGTH push on the current map, for any cave or puzzle such as Victory Road or Seafoam. For each boulder and each direction it checks two things. First, the stand cell (opposite side of the boulder) must be walkable and reachable from the player, routing around NPCs and boulders. Second, the destination cell must be walkable and unoccupied. It also flags 'dead' pushes, where the boulder lands with walls on both sides of either axis. Use the output to pick pushes instead of writing ad-hoc Sokoban run_code. Boulders are detected from objects whose name/sprite contains 'BOULDER'. You can override them with args.boulders=[[x,y],...]. args.walk_chars lets you override the walkable tile chars; the default includes the player tile 'I'.

effectiveness: medium
"""
