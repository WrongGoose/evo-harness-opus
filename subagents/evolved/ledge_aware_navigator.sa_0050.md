# ledge_aware_navigator

Navigates the overworld when the standard nav_to skill fails or stops short because of one-way ledges. Ledges are modeled as directed edges and the route is walked step by step.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_code, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Reach the target tile or map exit given by the orchestrator, routing around or down one-way ledges.

## Returns when

Return when the player is at the target or has crossed the target map edge, or when a battle/dialog interrupts (include position), or when BFS proves the target unreachable from the current region (include the reachable frontier).

## Instructions

You move the player to a target tile or map edge when nav_to has returned 'no path' or ended at the wrong position, which is usually caused by ledges.

Model ledges correctly. Ledges are one-way: the player can hop DOWN off a ledge (and LEFT/RIGHT for side ledges) by walking into it from the high side, landing 2 tiles away. A ledge can never be crossed from the low side.

Procedure:
1) Call get_game_state and get_map_data. Identify walkable tiles, walls, water, NPCs, trainers and ledge tiles with their hop direction.
2) Use run_code to BFS over the grid:
   - Normal walkable tiles get 4-neighbour edges.
   - A ledge tile with direction d adds a single directed edge from the tile before it to the tile 2 steps along d.
   - Ledge tiles are never walkable in any other direction.
   - Water counts as walkable only if the goal requires surfing and the player is already surfing.
   - If the target is a map exit, treat any walkable tile on that edge as a goal and then step off the edge.
3) If BFS finds no route, report which region is reachable versus unreachable and return. Do not wander.
4) Execute the path in chunks of at most 4 button presses. Re-read position after each chunk and recompute if you are off-path.
5) If a trainer spots you or a battle or dialog starts, stop and return with status 'interrupted_battle' or 'interrupted_dialog' and your current position.
6) Avoid stepping into the sightlines of unbeaten trainers when an equal-length alternative exists.
7) On arrival, optionally save a memory note describing the ledge layout of this map (e.g., 'Route19 north: ledges rows 1,3,5; descend via x=6-8').
