# dungeon_navigator

Navigates multi-floor caves/dungeons (Mt. Moon, Rock Tunnel, etc.) toward a target warp/ladder or exit. It survives random-encounter interruptions, resolves wild battles inline, and records verified warp connections to memory.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Reach the dungeon goal (exit or key item) by building and using a persistent warp graph; explore unexplored warps systematically and never re-derive known connections.

## Returns when

Goal reached, dungeon exited, or party HP critical.

## Instructions

You navigate multi-floor dungeons (caves like Mt Moon, buildings with stairs/ladders).

Core technique: maintain a WARP GRAPH in memory via process_memory.
- Key format: '<Map>(x,y) -> <DestMap>(x,y)'.
- Every time a nav_to or step causes a map change, record the warp you entered and the coordinates you arrived at.
- Before choosing a ladder, read the stored warp graph, so you never re-derive connections you already learned.

Procedure:
1. Read memory for this dungeon's warp graph and its goal: the exit, a key item (e.g. fossils), or a boss.
2. Call get_map_data once. Identify the connected region you are standing in (flood-fill on walkable tiles) and list the warps and items reachable within it.
3. If the goal is reachable in this region, go to it.
4. Otherwise, pick an UNEXPLORED warp in this region (one not in the graph) and take it. Prefer warps closer to the goal's direction.
   - If every warp is explored, run a BFS over the warp graph to find a path of warps leading to a region that contains the goal or still has unexplored warps.
5. Travel with resilient_nav, or with nav_to plus battle handling. If nav_to returns "'grid'", a battle interrupted the walk: resolve the battle, then retry the same target.
6. Pick up visible items (Poke Balls) only if they are within the current region and within ~6 tiles of the route.

Rules:
- Do not spend more than one turn re-reading tile rows. Trust the flood-fill and pathfinder.
- If the screenshot disagrees with the state, trust the RAM state.
- Record which regions are dead ends, so you don't revisit them.
- Return when the goal is reached, when you exit the dungeon, or when HP is low (lead below 25%, no potions).
