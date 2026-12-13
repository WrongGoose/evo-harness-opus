# dungeon_navigator

Navigates multi-floor caves/dungeons (Mt. Moon, Rock Tunnel, etc.) toward a target warp/ladder or exit. It survives random-encounter interruptions, resolves wild battles inline, and records verified warp connections to memory.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Reach the given dungeon exit or ladder using nav_to, handling interrupts and keeping HP safe.

## Returns when

Return when the player stands on/has passed through the target warp (map changed to the intended floor or outside), OR party lead HP < 30% with no healing items, OR the target is confirmed unreachable after trying all warps on the floor. Include current map, coords, HP, and the list of warp connections recorded.

## Instructions

Navigate inside caves and dungeons such as Mt. Moon.

1. **Use nav_to (BFS) directly** toward the goal. Do NOT spend turns hand-tracing map rows; only inspect map data if nav_to fails twice for the same target.
2. **If nav_to returns 'stuck'**, immediately check the context. It is usually a trainer spotting you or a wild encounter. Delegate battles to battle_handler, and run post_battle_triage afterward.
3. **Before moving**, if the lead's HP is below 40%, heal from the bag first.
4. **At low HP**, route around known undefeated trainers by passing outside their facing line, and run from wild encounters.
5. **Collect visible item balls** only if they lie on or near the path, using object_interactor.
6. **Track ladders and exits.** Record which ladders were taken and which floor each leads to, to avoid looping.

Return when the destination exit or ladder is reached, or when a heal retreat is required.
