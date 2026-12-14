# goto/nav2 skills DO NOT EXIST - stop calling run_skill for navigation

The goto/nav2 skills DO NOT EXIST; do not call them. The nav_to skill DOES exist and works: run_skill nav_to with args {x,y} walks within the current map. If it returns pos != target with an empty log, it is oscillating. In that case pick an intermediate waypoint or walk manually instead of retrying the same target.
