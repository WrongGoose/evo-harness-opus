# Stop hand-tracing pathfinder grids; avoid warp pads explicitly

On Silph 5F the agent wasted ~30 steps re-reading grid rows and re-running finders without moving. Rule: run the finder ONCE, excluding warp tiles and NPC tiles (except the destination). Then press the first chunk of moves (max ~8) and re-check the position. If the route crosses a teleport pad, nav_to to an intermediate tile just before it and walk around manually. Beaten trainers stay solid: path around them or try another column, and don't re-talk.
