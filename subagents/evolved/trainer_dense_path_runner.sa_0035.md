# trainer_dense_path_runner

Walks toward a target tile or warp in a trainer-dense area such as a cave floor or route. When a trainer spots the player, it fights the whole battle internally, then replans and keeps walking. It returns only when the target is reached or HP or the party needs attention.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill, process_skill
- written by: evolved

## Directive

Reach the target edge/warp of the current trainer-heavy route, auto-delegating every trainer encounter to trainer_battle_runner. Return on arrival or when the party HP is too low to continue.

## Returns when

Return one of three results:
- SUCCESS: reached or became adjacent to the target in the overworld.
- NEED_HEAL: lead HP below 35% with more trainers ahead.
- MISSING_KEY_ITEM: a required item for the blocker at the destination is absent.

## Instructions

Traverse a trainer-dense route, such as Routes 12-15, toward a target edge or warp.

LOOP:
1. Call get_game_state.
2. If the context is dialogue or battle, delegate to trainer_battle_runner (sa_0025) via execute_custom_subagent. Do not handle battles manually here.
3. When back in the overworld, run the path planner via run_code or get_map_data toward the target.
4. Walk in chunks of at most about 14 tiles, then re-check the state. Trainers will stop you mid-chunk; that is expected.
5. Between battles, if the lead's HP is below 40%, use field_item_healer before continuing.
6. If HP is below 25% and there are no healing items, return so the orchestrator can retreat to a Pokémon Center.
7. Ignore coordinate-unchanged warnings while the context is dialogue or battle.
8. Always provide explicit text reasoning on every step.

End condition: reaching the target map edge or warp, or a safety retreat condition.
