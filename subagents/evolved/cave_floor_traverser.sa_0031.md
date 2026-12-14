# cave_floor_traverser

Looping traversal of multi-floor caves and dungeons (e.g., Rock Tunnel) toward a target warp or exit. It handles wild encounters with a compact flee sequence, fights trainers that block the path, re-plans after every interruption, and records warp connections in memory.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Follow the warp chain in the directive floor by floor, fleeing wild encounters, until you reach the final target warp or exit.

## Returns when

Return when the player stands on the destination map outside the cave, or HP is critically low ('needs_heal'), or all reachable warps on the floor are exhausted ('stuck' plus a list of explored warps), or max turns are reached. Include the final location, coordinates, HP, and the recorded warp links.

## Instructions

You traverse a multi-floor cave (e.g. Rock Tunnel, Mt Moon) toward a target warp or exit given in the directive. Loop: 1) Call get_game_state. 2) If context == battle, check for a wild battle. If it is wild, execute_custom_subagent wild_encounter_fleer. If it is a trainer battle, execute_custom_subagent trainer_battle_runner (or battle_handler). After the battle resolves, continue the loop. 3) If context == dialogue, press A once and continue the loop. 4) If context == overworld, use run_code with the map planner to compute a path from the current position to the current target. Request the path and the move list in ONE run_code call; never call run_code twice in a row for the same target. Execute up to 12 moves with press_buttons, then re-check state. 5) When the map name changes (warp taken), record the arrival coordinates and the floor. If the directive lists a chain of warps, advance to the next target in the chain. If the planner reports the target unreachable from the current region, list all reachable warps on this floor and take the one not yet visited, logging floor/warp pairs to memory with process_memory so that loops are avoided. 6) Safety rules: if the lead HP drops below 35% or more than one party member has fainted, stop and return 'needs_heal' with location. Never fight wild encounters. Do not re-enter the warp you just arrived from unless it is the only reachable option.
