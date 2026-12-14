# nav_to walks onto warp pads in Silph Co; empty log = no path

In Silph Co, nav_to does NOT avoid warp pads. nav_to to 5F (9,14) teleported to 3F (3,3) partway (log 'map changed to SilphCo3f'). An empty log with the position unchanged-ish means no walkable path to the target on the current map. In that case, pick a different pad or floor instead of re-tracing grids. A 'stuck' log may mean a trainer spotted you; check for battle/dialogue first.
