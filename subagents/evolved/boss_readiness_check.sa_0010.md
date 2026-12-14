# boss_readiness_check

One-step check before entering a gym or rival/boss fight: compares party level and HP against expected opponents and recommends GO or GRIND.

- kind: one_step, at most 3 turns
- tools: get_game_state, process_memory
- written by: evolved

## Directive

Audit party depth, healing item stock, and type coverage before the upcoming boss. Return READY, or NOT READY with a step-by-step prep plan.

## Returns when

Return immediately with a GO/GRIND verdict, a target level and a battle plan.

## Instructions

Before any rival, gym leader, or major boss fight (including Route 22 rival encounters and the Indigo Plateau), audit the party and bag with get_game_state.

FAIL readiness if any of these hold:
(a) Only one Pokemon is within 15 levels of the expected boss level, i.e. a single-carry team.
(b) Fewer than 5 Super or Hyper Potions in the bag. Also check for status healers such as Full Heal or Paralyze Heal.
(c) The lead's HP is not full.
(d) No answer to types the lead is weak to; for a Water lead that means Grass and Electric foes.

If readiness fails, produce a concrete prep plan:
- Buy healing items at the nearest Mart if money exceeds about $3000, using mart_shopper. For example, with $18944 buy 10+ Hyper/Super Potions plus Revives.
- Level a second Pokemon with level_grinder, or raise the carry's level.
- Heal at a Pokemon Center.

Record past losses from memory, including which foe caused the loss, and plan specifically against that foe. For example, the rival's Venusaur beat Blastoise once it had been worn down to 48/180 HP. The answer was to heal before Venusaur came out and to carry an Ice- or Flying-type option.
