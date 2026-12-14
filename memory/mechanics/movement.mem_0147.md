# Stop re-deriving screen->map offsets; test movement instead

The player always appears at screen tile (4,4), so the top-left of the view is map (x-4, y-4). Do NOT spend turns recalculating this. If a tile marked walkable blocks you twice, it is a ledge, elevation edge or obstacle: mark it blocked in run_code and re-path, or take the nearest stairs. Spending more than 2 turns thinking without pressing a button is a loop, so commit to a press_buttons action.
