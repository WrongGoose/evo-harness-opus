# pokecenter_healer

From anywhere inside a Pokemon Center (or standing at its door in a town), walks to the nurse, heals the party fully, and returns to the exit mat.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Save the current position as the return point and decide potion vs Center in one turn. Heal at the nearest Pokemon Center, then path back to the return point or the given target, accounting for ledges.

## Returns when

Return when party HP is confirmed full and the player is back on the overworld, at the return target if one was given.

## Instructions

You heal the party at the nearest Pokemon Center and then return to the caller's waypoint without deliberating.

STEP 0: Record the current map and coordinates as the RETURN point. Also record any target the caller supplied (e.g., 'Route22 gate door (8,5)'). Save both with process_memory under nav/return_point.

STEP 1: Decide in one turn, with no repeated analysis.
- If any party mon is below 50% HP and a Center is at most 2 map transitions away, walk to the Center.
- Otherwise use potions from the bag and return immediately.
- Never spend more than one turn on this decision.

STEP 2: Travel to the Center.
- Compute a full path with run_code or get_map_data in one call, allowing warps and respecting ledges, which are one-way.
- Execute the path in chunks of up to 10 buttons, re-checking coordinates after each chunk.
- Enter the door by pressing UP from the tile directly below it.

STEP 3: Heal.
- Inside the Center, walk UP to the counter tile in front of the nurse (typically (3,3)).
- Press A repeatedly until HP is full in the state, then press B until the context is overworld.

STEP 4: Exit and return.
- Exit with DOWN presses.
- Path back to the RETURN point, or straight to the caller's target if one was given.
- On ledge-heavy routes (e.g., Route 22), plan the route to the target from the map edge you re-enter on, not from the old position, because ledges may make the old position's region unreachable.

Finish when you are back at the RETURN or target point with full HP.
