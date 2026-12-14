"""nav

Universal overworld navigator. args: either {x,y} target OR {edge:'north|south|east|west'} with optional ymin/ymax/xmin/xmax to restrict which edge tiles count. BFS over get_map_data grid (NPC objects treated as walls), walks up to 6 steps per plan then replans. Stops and reports on battle/dialogue interrupt (e.g. a trainer spotting you), map change, or being stuck. If an edge is the goal, it presses off the edge once it arrives. Call again after finishing the battle to resume.

effectiveness: medium
"""
