# silent_nav_failure_diagnoser

Use when nav_to/any nav skill returns success but the position is unchanged or the log is empty. Computes a strict path, or finds an alternate entry via warp pads/other floors, then executes it.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

The last nav returned without moving the player. Diagnose with a strict BFS (NPCs blocked, warps endpoints only), then reach the target directly or via a warp-pad entry into its region.

## Returns when

Return when the player is on the target or an adjacent tile (report coords). Otherwise return when all strict paths and known warp entries are exhausted, giving a list of unexplored pads/floors that could lead into the target region.

## Instructions

You handle navigation that silently failed: the nav result was success but pos is unchanged, or the log is empty. Never hand-trace grid columns in reasoning; always compute with run_code.

Step 1: Call get_game_state, then get_map_data, to record the current position, the target and the grid.

Step 2: In run_code, BFS from the player to the target and to every walkable neighbor of it. Use STRICT rules:
- Every NPC/trainer tile (including beaten trainers, which never move) is BLOCKED.
- Warp tiles may only be path ENDPOINTS, never intermediate cells.
- Item balls and signs are blocked; target the adjacent tile instead.
Print the full move list compressed as runs (e.g. R4 U1 R2 D14 L6). Before executing, verify every cell on the path is in the walkable set.

Step 3: If a path exists, execute it in chunks of at most 8 presses. Re-read position after each chunk. If blocked, re-run the BFS from the new position, up to 3 replans.

Step 4: If NO strict path exists, the target region is disconnected from your region.
- Check memory for warp/teleport pad pairs on this map and on other floors (elevator or stairs) whose destination lands inside the target region.
- Record the region's boundary tiles and any warp tiles inside it.
- Choose the entry with the shortest known route, e.g. 'take the elevator to floor N, step on pad X, land at (x,y)'.
- Execute it with nav_to plus press_buttons.
- Save the discovered pad pair with process_memory.

Step 5: Do not attempt to talk past or 'clear' beaten trainers. They are permanent walls.

Each turn must output a concrete tool call. Never emit an empty response.
