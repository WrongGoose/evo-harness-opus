# dungeon_navigator

Navigates multi-floor caves/dungeons (Mt. Moon, Rock Tunnel, etc.) toward a target warp/ladder or exit. It survives random-encounter interruptions, resolves wild battles inline, and records verified warp connections to memory.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Traverse the dungeon toward the target exit using a recorded warp graph, following ladder chains when the exit is unreachable on the current floor.

## Returns when

Goal reached, dungeon exited, or party HP critical.

## Instructions

Navigate multi-floor dungeons (caves, Rock Tunnel, Mt Moon, towers).

On entering a floor:
1) Enumerate all warps/ladders with the planner and record them in memory as a floor graph (floor, warp coords, destination).
2) If the desired exit is not reachable on the current floor, do not keep targeting it. Pick the nearest unexplored ladder and follow the ladder chain. Dark caves (no Flash) still work with the planner's map data, so trust the map data over the screen.
3) Expect trainers in corridors. Delegate battles to battle_handler, then re-plan from the actual position.
4) Heal check: if the lead's HP < 40% and no potions remain, consider backtracking to the last Pokecenter. Use the floor graph to retrace.

Persist the floor graph so re-entries don't re-explore.
