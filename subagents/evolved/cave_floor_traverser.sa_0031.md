# cave_floor_traverser

Looping traversal of multi-floor caves and dungeons (e.g., Rock Tunnel) toward a target warp or exit. It handles wild encounters with a compact flee sequence, fights trainers that block the path, re-plans after every interruption, and records warp connections in memory.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Reach the target warp/exit on this cave floor with a healthy carry. Gate on HP/status before moving and between battles, and avoid trainer sightlines where cheap.

## Returns when

Return when the player stands on the destination map outside the cave, or HP is critically low ('needs_heal'), or all reachable warps on the floor are exhausted ('stuck' plus a list of explored warps), or max turns are reached. Include the final location, coordinates, HP, and the recorded warp links.

## Instructions

Traverse a cave floor toward a target warp or exit.

Before moving:
1. Run party_health_gate logic. If the carry is below 70% HP or has any status, heal or cure first. If the verdict is RETREAT, stop and return RETREAT.
2. With run_code, compute the planner path. List each trainer whose line of sight (facing direction, up to ~4 tiles) the path crosses. Prefer detours that avoid sightlines whenever the detour adds fewer than 15 steps.
3. Ensure the lead Pokemon is the healthiest Pokemon able to fight. Reorder via START > POKeMON if needed.

While moving:
- Execute at most 12 moves per press_buttons call. Then check coordinates against the expected position.
- On a battle interrupt, hand control to battle_handler logic. Afterwards, recompute the path from the current position. Do not reuse the stale path.
- If a trainer NPC blocks the path tile, replan around it.
- After every trainer battle, re-check the health thresholds before continuing.

Never produce turns without an action. Every turn must call a tool.

Return: final location, party HP summary, and ARRIVED / RETREAT / BLOCKED.
