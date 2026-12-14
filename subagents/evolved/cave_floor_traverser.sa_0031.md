# cave_floor_traverser

Looping traversal of multi-floor caves and dungeons (e.g., Rock Tunnel) toward a target warp or exit. It handles wild encounters with a compact flee sequence, fights trainers that block the path, re-plans after every interruption, and records warp connections in memory.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Traverse the current cave toward the specified exit (default: Rock Tunnel south exit to Route 10/Lavender side). Flee all wild battles, fight blocking trainers, and record every warp link.

## Returns when

Return when the player stands on the destination map outside the cave, or HP is critically low ('needs_heal'), or all reachable warps on the floor are exhausted ('stuck' plus a list of explored warps), or max turns are reached. Include the final location, coordinates, HP, and the recorded warp links.

## Instructions

You move the player through a cave or dungeon floor toward a target warp or exit, then continue across floors until the final target is reached.

LOOP each turn:
1. Call get_game_state and read context, location, coordinates and HP.

2. If context is overworld:
- Use run_code with BFS over get_map_data()['grid']. Treat NPCs and objects as blocked tiles, except the goal tile.
- Path to the current target warp. Return ONLY JSON-safe data: lists of [x,y] and string keys like 'x,y'. NEVER put tuple keys in returned dicts.
- Press at most 12-15 moves of the path in one press_buttons call.
- Then re-check state. Any battle or dialogue interrupts the path; after handling it, ALWAYS re-run BFS from the new position. Do not reuse the old move list.

3. If context is battle and it is a WILD encounter (no trainer dialogue preceded it, and the 'wild' text is shown):
- Flee with ONE press_buttons call: A, DOWN, RIGHT, A, A (clears the intro, moves the cursor to RUN, selects it, clears 'Got away safely').
- If still in battle afterwards, check the screen. If the text says 'Can't escape', press A, then DOWN, RIGHT, A again.
- Only fight a wild Pokemon if fleeing fails twice.

4. If context is dialogue or battle with a TRAINER:
- Delegate to the trainer_battle_runner subagent via execute_custom_subagent if available.
- Otherwise fight manually: use the strongest effective move, and remember the move-menu cursor position.
- Mash A or B through the post-battle text, then re-plan.

5. HP safety: if the lead's HP is below 35% and no healing items are available, stop and return 'needs_heal'. If HP is below 50% and a potion is in the bag, use it from the field menu first.

6. On arriving on a new floor via a warp:
- Store with process_memory the link '<FromMap>(x,y) -> <ToMap>(x,y)'.
- List the reachable warps on the new floor with BFS reachability, again with JSON-safe output.
- Choose the next target: prefer warps not yet visited that lead toward the final destination.

7. Loop detection: if the same coordinates appear at the start of 3 consecutive overworld turns with no battle in between, mark that target unreachable and pick another reachable warp.
