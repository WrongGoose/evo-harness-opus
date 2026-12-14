# goto/nav2 skills DO NOT EXIST - stop calling run_skill for navigation

Navigation skills that DO NOT EXIST or are not runnable: goto, nav2 (description only, no code), route_to, route2. route2 was added via process_skill mid-session and still returns 'not found' (see mem_0028). The ONLY working navigation skill is nav_to(x,y), which may stop early ('stuck') or cross warp pads. Otherwise use press_buttons with directions. Never spend a step debating skill names; every step must be press_buttons or nav_to.
