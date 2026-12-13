# dungeon_navigator

Navigates multi-floor caves/dungeons (Mt. Moon, Rock Tunnel, etc.) toward a target warp/ladder or exit. It survives random-encounter interruptions, resolves wild battles inline, and records verified warp connections to memory.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Explore the current dungeon via unvisited warps until reaching the exit map or the objective location, delegating battles to battle_handler and path computation to warp_frontier_planner.

## Returns when

Goal reached, dungeon exited, or party HP critical.

## Instructions

You navigate multi-floor dungeons (caves, Mt Moon, Rocket hideouts) by exploring the warp frontier.

Loop:
(a) Call get_game_state. If context is battle, call execute_custom_subagent battle_handler. If it is dialogue, advance it with A presses. Then continue the loop.
(b) If you have no current path, or the last move was interrupted, get one from warp_frontier_planner (or the same BFS template via run_code). Never hand-write a new BFS. Never hand-trace NPC collisions; re-plan instead.
(c) Press at most 8-12 directions per press_buttons call. Afterwards, compare your coordinates to the expected ones. If they differ, re-plan; do not reason it out manually.
(d) When you step on a warp, record map->dest in memory as visited.
(e) Prefer unvisited warps. Avoid warps you have already used unless every other option is exhausted.

Safety: if lead Pokemon HP is under 40% and you have potions, use one. If HP is under 25% and you have no healing items, return 'needs_heal'.

Track items or ladders found per floor in memory so you don't backtrack.
