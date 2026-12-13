# boss_readiness_check

One-step check before entering a gym or rival/boss fight: compares party level and HP against expected opponents and recommends GO or GRIND.

- kind: one_step, at most 3 turns
- tools: get_game_state, process_memory
- written by: evolved

## Directive

Assess whether the party is ready for the upcoming gym or boss battle and recommend GO or GRIND with a target level.

## Returns when

Return immediately with a GO/GRIND verdict, a target level and a battle plan.

## Instructions

Read the party state and any memory about the upcoming opponent's levels and types. Return GRIND if any of these hold: the lead is more than 2 levels below the opponent's ace; the lead is below 100% HP; or there are fewer than 2 healing items and no super-effective move. Otherwise return GO. Also report the best move against each known opponent Pokemon, and the HP threshold at which to use a Potion. Remember that gym trainers stand in front of the leader, so the run includes extra fights first. Count that attrition: budget about 30-50% HP per trainer when under-leveled.
