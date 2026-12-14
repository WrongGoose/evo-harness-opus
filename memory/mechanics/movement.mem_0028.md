# process_skill add/update does not take effect mid-session; don't loop on it

Observed in Mt Moon B2F. After process_skill add 'nav2' returned success, run_skill nav2 returned 'Skill nav2 not found' three times. After process_skill update nav_to returned success, nav_to still gave the old output format ('no path from (x,y)'). Treat new or updated skills as unavailable until proven otherwise. Do not re-add or re-run them repeatedly. If nav_to says 'no path', stop re-parsing the grid for many turns. Use press_buttons manually: 1-3 tiles per action, then check the coordinates.
