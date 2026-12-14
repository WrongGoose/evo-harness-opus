# goto/nav2 skills DO NOT EXIST - stop calling run_skill for navigation

goto/nav2 skills DO NOT EXIST; do not call them. nav_to DOES exist and works: run_skill nav_to {x,y} on the current map, which returns 'arrived' or 'stuck'. 'stuck' often means a trainer's sight line started a battle, so check the context.
