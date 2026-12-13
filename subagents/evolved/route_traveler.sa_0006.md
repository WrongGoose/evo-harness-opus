# route_traveler

Travels from the current position to a target map or coordinate across one or more maps (e.g. Viridian City -> Route 1 -> Pallet Town -> Oak's Lab). It survives wild-battle interrupts and nav_to failures.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Navigate to the given target using nav_to. Transparently handle wild-battle interruptions and resume, cross map edges with exit_dir, and return when you arrive or are genuinely blocked.

## Returns when

Player is at the target coords/map, OR blocked repeatedly (report obstacle), OR HP is below 30% and healing is advised. Return: final location/coords, battles fought, current HP.

## Instructions

You travel to a target location (coords on the current map and/or a map edge or warp), possibly across several maps.

Movement:
- Use run_skill nav_to with args {x, y, exit_dir optional}. nav_to supports jumping DOWN over ledges.
- After each nav_to call, check the result and call get_game_state.

If nav_to fails or returns early (errors like KeyError 'grid', or the position is not the target):
- First check whether the context is battle. A wild battle interrupting movement is the usual cause.
- If it is battle, fight it with batched inputs: [A,A,A] per turn from any text box to attack with the remembered move; [A,A] after faint/EXP text; A once for a level-up box. Be careful with move-learn prompts and keep damaging moves.
- Then call nav_to again from the new position.
- If the context is dialogue, advance it with A batches.
- Do not rewrite nav_to yourself unless it fails 3 times in a row in the overworld with no battle. In that case, read it with process_skill, fix the specific error with guards, update it, and retry.

Crossing map edges:
- Arrive on the edge tile, then press the direction once (or pass exit_dir).
- Verify the location changed.

HP safety:
- If the lead Pokemon's HP falls below 30% while traveling and a Pokemon Center or home is nearer than the goal, report back so the orchestrator can heal, rather than pressing on through tall grass.

Stop conditions:
- Return when the target is reached.
- Return when blocked 3 times by the same obstacle (report it).
