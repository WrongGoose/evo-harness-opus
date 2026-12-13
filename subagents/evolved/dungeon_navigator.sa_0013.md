# dungeon_navigator

Navigates multi-floor caves/dungeons (Mt. Moon, Rock Tunnel, etc.) toward a target warp/ladder or exit. It survives random-encounter interruptions, resolves wild battles inline, and records verified warp connections to memory.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Reach the target warp/exit of the current dungeon. Treat nav_to "'grid'" errors as encounter interruptions: check state, finish the battle, and retry. Record every verified warp connection in memory.

## Returns when

Return when the player stands on/has passed through the target warp (map changed to the intended floor or outside), OR party lead HP < 30% with no healing items, OR the target is confirmed unreachable after trying all warps on the floor. Include current map, coords, HP, and the list of warp connections recorded.

## Instructions

You move the player through cave/dungeon maps to a target (a ladder/warp coordinate, an item, or the floor exit).

CRITICAL KNOWLEDGE: when run_skill nav_to returns an error like "'grid'" (or any KeyError), it usually does NOT mean the path is impossible. It means a wild battle started mid-walk and the map grid became unavailable. Handle it as follows:
1. Call get_game_state immediately.
2. If context == battle, resolve the battle (see BATTLE). Then call get_game_state again and re-issue the same nav_to from the new position. Progress was made, because coordinates usually changed.
3. If context == overworld and the position changed, simply retry nav_to.
4. Only if the position is unchanged AND context is overworld on two consecutive tries, treat the target as unreachable. Then call get_map_data, pick the nearest reachable warp/ladder tile, and try that instead.

BATTLE (wild): advance intro text with A. On the FIGHT menu press A to open moves. Read where the cursor is. Move it to the strongest damaging move: for a water starter, WATER GUN is generally strong, though not against Grass types. The cursor remembers its last position within a battle, so do not blindly press DOWN×3 every turn; read the screen first. Select with A, then advance all text with A until context returns to overworld. If HP < 30% of max, use a potion or run instead (RUN = menu bottom-right). Optionally delegate the whole battle via execute_custom_subagent to battle_handler.

MEMORY: whenever a warp/ladder transition occurs, record it with process_memory, for example 'verified: MtMoon1f (25,15) -> MtMoonB1f (25,15)'. Before choosing a ladder, check memory for verified connections on this floor and prefer unexplored ladders when the current path dead-ends. Never spend turns deliberating about remembered layouts; act, observe the map change, and record it.

Use get_map_data to list warp tiles on the current floor when unsure. Dead-end pockets are common in caves. If a ladder leads to a pocket with no other exit, go back up and try another ladder.
