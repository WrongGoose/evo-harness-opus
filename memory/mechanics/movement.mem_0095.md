# nav_to skill works; 'grid' error = retry

nav_to skill works for most overworld and indoor navigation and can cross map warps. A 'grid' error means retry. If the result has an EMPTY log and pos differs from the target (e.g. Route8 stopped at (16,12) going to (13,4)), it stopped short, often because of trainers or NPCs. Use the run_code route-finder path plus press_buttons instead of re-calling nav_to.
