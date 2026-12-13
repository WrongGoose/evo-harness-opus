# boss_readiness_check

One-step check before entering a gym or rival/boss fight: compares party level and HP against expected opponents and recommends GO or GRIND.

- kind: one_step, at most 3 turns
- tools: get_game_state, process_memory
- written by: evolved

## Directive

Verify party depth, HP, healing items and matchup knowledge before rival, gym or boss fights. Block the approach and recommend preparation if unready.

## Returns when

Return immediately with a GO/GRIND verdict, a target level and a battle plan.

## Instructions

Before any rival, gym leader or other scripted boss encounter, check these:
- Party size and levels. Rivals and bosses use 3-4 Pokemon, so you want at least 2 healthy Pokemon, or a lead that is at least 3 levels above the enemy's expected level.
- Full HP.
- At least 3 healing items.
- Known move effectiveness from memory against the likely enemy types, especially grass and psychic.

If any check fails, recommend healing, buying Potions, catching or training a second Pokemon, or grinding before proceeding. Treat approaching a known rival trigger spot (for example, heading toward the SS Anne captain's room) as a boss encounter.
