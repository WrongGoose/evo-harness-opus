# goto/nav2 skills DO NOT EXIST - stop calling run_skill for navigation

goto, nav2 and nav_to skills DO NOT EXIST or have no executable code. Calling run_skill for navigation always fails. A process_skill 'update' that adds code reports success, but the code does NOT become runnable this session; this was retried at step ~3765 and still failed. Navigate ONLY with press_buttons using planned coordinate routes.
