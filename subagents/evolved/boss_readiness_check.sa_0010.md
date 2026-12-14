# boss_readiness_check

One-step check before entering a gym or rival/boss fight: compares party level and HP against expected opponents and recommends GO or GRIND.

- kind: one_step, at most 3 turns
- tools: get_game_state, process_memory
- written by: evolved

## Directive

Assess readiness for the upcoming boss fight (HP, status, PP, items, battle style, intervening trainers) and return GO or NOT_READY with the corrective action.

## Returns when

Return immediately with a GO/GRIND verdict, a target level and a battle plan.

## Instructions

Before challenging a gym leader or rival, run a checklist and return GO or NOT_READY with reasons.

(a) Party HP >= 90% and no status ailment. In Gen 1, poison keeps draining HP on the overworld, so cure it.
(b) The lead's main damaging moves each have >= 50% PP. Low PP means visiting a Center first.
(c) At least 3 healing items. Read the bag cache 'inventory/bag_order' and note which are SUPER POTION or better.
(d) Options set to SET battle style. If not, invoke battle_options_optimizer.
(e) Gym trainers between the entrance and the leader: list known positions from memory. Note whether the planned path will trigger them. If so, budget HP/PP for those fights and re-heal if they drain below thresholds before reaching the leader.
(f) Type check: leader's known types vs the lead's moves. For Poison-type leaders (Koga), prefer Psychic/Ground moves and carry ANTIDOTEs.

If NOT_READY, state the exact corrective action (e.g., 'return to Center at (19,28) then press UP'). Write the verdict to memory.
