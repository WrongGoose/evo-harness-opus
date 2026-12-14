# battle_status_recovery

One-shot decision helper invoked inside a battle when the active Pokemon is confused, disabled, paralyzed, poisoned or asleep, or has lost more than 25% HP to self-hits. It chooses switch, item, or attack and executes the exact button sequence.

- kind: one_step, at most 6 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Cure any post-battle status condition with bag items first; only backtrack to a Pokemon Center if no cure exists and the HP math says the trip forward is unsafe.

## Returns when

Return once the corrective action has executed and the battle is back at the action menu or has ended; report active mon, HP, status, and remaining disabled move if any.

## Instructions

Run this after any battle that leaves a party member with a status condition, especially POISON in the overworld.

1. Check the bag (START, ITEM) for Antidote, Full Heal, Paralyze Heal, Burn Heal, Awakening, Ice Heal, or Full Restore. If a matching cure exists, use it on the affected mon immediately in the field.
2. If no cure item exists, estimate the drain. Poison costs 1 HP per 4 steps walked. Compare steps-to-nearest-Center vs steps-to-destination.
   - If HP is above (steps-to-destination / 4 + 30) and the route ahead has few trainers, continue on.
   - Otherwise go to the nearest Center.
   - Prefer continuing forward if a Center exists at the destination town.
3. Note: a gate building (e.g., Route15Gate1f) connects the two halves of a route. Entering from the east puts you at the gate's east door. Its west door exits toward the city side.
4. After curing or healing, record to memory: which cure was used, and the HP lost if you backtracked.
5. Remind the orchestrator to buy 3-5 Antidotes at the next Mart if the bag has none.
