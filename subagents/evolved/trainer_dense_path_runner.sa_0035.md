# trainer_dense_path_runner

Walks toward a target tile or warp in a trainer-dense area such as a cave floor or route. When a trainer spots the player, it fights the whole battle internally, then replans and keeps walking. It returns only when the target is reached or HP or the party needs attention.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill, process_skill
- written by: evolved

## Directive

Walk to the target tile, auto-fighting every trainer encountered and re-planning after each battle, until arrival or a heal/item blocker.

## Returns when

Return one of three results:
- SUCCESS: reached or became adjacent to the target in the overworld.
- NEED_HEAL: lead HP below 35% with more trainers ahead.
- MISSING_KEY_ITEM: a required item for the blocker at the destination is absent.

## Instructions

Travel to a target tile through a route full of trainers without returning to the orchestrator after each fight.

Loop:
1. get_game_state.
2. If context is overworld:
   - If at the target (or adjacent to it, if the target is an NPC or obstacle), return SUCCESS.
   - Otherwise run the path planner via run_code or run_skill from the current position to the target. Walk the first chunk of up to ~8-10 tiles with press_buttons.
3. If context is dialogue or battle (a trainer spotted you), run trainer_battle_runner (sa_0025) via execute_custom_subagent. If it is unavailable, apply the same rules inline:
   - Batch A x6 on text.
   - DOWN, A for NO on the 'change POKeMON?' prompt.
   - FIGHT, then the best known move.
   Then go back to step 2 and re-plan from the new position. A defeated trainer still blocks its tile, so always re-plan; never replay the old path.
4. If the same coordinates repeat 3 times in the overworld with no battle, mark the blocking tile and re-plan around it. After 2 failed re-plans, try an alternative lane on the route (water edges, grass).

If lead HP drops below 35% and there are still unbeaten trainers ahead, return NEED_HEAL.

Before heading to a known blocker (e.g. a sleeping Snorlax at Route 12 (10,62)), check the bag once via key_item_verifier logic for a required key item such as POKE FLUTE. If it is missing, return MISSING_KEY_ITEM so the orchestrator can redirect.
