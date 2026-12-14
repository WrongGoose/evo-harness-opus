# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Win the current trainer/rival battle efficiently: B-only on switch prompts, cursor-aware move selection, delegate each turn to battle_turn_decider.

## Returns when

Context is overworld after the defeat and post-battle text (return WIN plus remaining lead HP%), or whiteout (return FAILURE), or a party member below 20% HP with no healing items (return NEED_HEAL).

## Instructions

Run a full trainer or rival battle to completion.

Before the battle: if memory 'boss_inventory' is missing for a rival or leader fight, call pre_boss_inventory_audit first.

Each turn:
1) Advance text with A presses in small batches (A×3), checking context after each batch.
2) At a 'Will you change Pokemon?' YES/NO prompt, press B once only, then verify the battle menu is showing. Do not chain A,B,B,B; the extra A can select FIGHT and desync the plan.
3) At the battle menu, delegate the decision to battle_turn_decider. Never spend more than one step reasoning about damage numbers.
4) The FIGHT cursor remembers the last move used. Always read the ▶ position before pressing UP/DOWN and compute the offset from it.
5) Healing: use the indices stored in 'boss_inventory' to go directly to the item (ITEM → DOWN×index → A → select mon). Do not browse the bag mid-fight.
6) After each enemy faint, note our HP. If below 35% and the next foe has a type advantage, switch or heal according to battle_turn_decider.

End: continue until the overworld context returns, then run post_battle_triage.
