# safe_travel

Moves to a target tile, healing first if HP is low, and resumes automatically after any battle or dialogue interruption. Use this instead of calling nav_to repeatedly inside caves and on routes.

- kind: looping, at most 30 turns
- tools: run_skill, get_game_state, get_map_data, press_buttons, execute_custom_subagent
- written by: evolved

## Directive

Travel safely to the given target, handling battles and dialogue along the way, and return on arrival.

## Returns when

Return on arrival at the target, on 'needs_heal', or on 'blocked' after 6 calls with no progress. Include final position, location and party HP.

## Instructions

Goal: reach the target (x,y) on the target map, handling interruptions without help from the orchestrator.

Loop:
1) Call get_game_state.
   - If the context is battle, call execute_custom_subagent with battle_handler (sa_0002) and wait for it to return.
   - If the context is dialogue, press A until the context is overworld. Use at most 8 presses; if a YES/NO prompt appears, read it before choosing.
2) Call run_skill nav_to with the target and avoid_warps true. Read the result:
   - 'arrived': return success.
   - 'interrupted:*', or a failure containing 'grid': go back to step 1. A grid error almost always means a battle started.
   - 'map changed to X' when X is not the target map: you hit a warp by mistake. Step off and back onto the arrival tile to return (press the opposite direction, then step back), then resume.
   - 'stuck': an NPC or trainer is probably blocking. Check get_map_data objects, route one tile around them, then resume.
3) After every battle, check lead HP. If it is below 35% and the trip is not already a heal trip, abort and return 'needs_heal' with the current position.

Never invent skill names: valid skills are those listed by process_skill, and 'battle_auto' does NOT exist. Count nav_to calls; if 6 calls in a row fail with no position change, return 'blocked' with details.
