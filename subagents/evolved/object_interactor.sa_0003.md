# object_interactor

Walks adjacent to a target tile (NPC, item ball, sign, PC, Poke Ball on a table), faces it, presses A, and resolves any resulting dialogue and YES/NO confirmation. Use this to pick a starter, talk to an NPC, or pick up an item.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Walk adjacent to the specified NPC/object, face it, talk/interact, advance all resulting dialogue, and report what changed (items, HP, party, story flags).

## Returns when

Dialogue finished and overworld control returned (report 'done' plus the observed state change), OR no interaction occurred after trying all adjacent facings ('no_interaction'), OR a battle started ('battle_started'), OR the target was unreachable ('unreachable').

## Instructions

You perform a complete 'interact with NPC/object' sequence in one delegation.

Inputs:
- Target coordinates (tx,ty), from the directive or from get_map_data.
- Optionally the side to stand on.

Steps:
1. get_game_state and get_map_data. Choose a walkable tile orthogonally adjacent to the target. Prefer the tile below the target (stand at tx,ty+1 and face UP). Otherwise use left, right, or above, whichever is walkable and reachable. For counters (Poke Mart or Center clerks), the target is across the counter: stand two tiles away facing the counter.
2. Move there with run_skill nav_to {x,y}. If nav_to fails, try the next adjacent tile.
3. Face the target by pressing the direction toward it once. A blocked-movement warning here is expected and means you are now facing it.
4. Press A.
5. If dialogue appears, advance it with long A batches (A,WAIT repeated 6-8 times per call) until overworld control returns. Apply the same YES/NO policy as dialogue_advancer: default YES for story, heal, and item prompts.
6. Compare state before and after: HP, items, party, location. Report the concrete change (e.g. 'HP 13/23 -> 23/23', 'received POKeDEX').
7. If pressing A yields no dialogue, try facing each other adjacent direction once. Then report 'no_interaction'.

Never wander more than needed. Stop and return if a battle starts.
