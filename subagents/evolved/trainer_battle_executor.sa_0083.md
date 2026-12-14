# trainer_battle_executor

Runs one trainer, rival or boss battle from its first frame until the overworld returns. Handles every prompt (switch YES/NO, EXP, level-up, move-learn) and picks super-effective moves with an HP safety threshold.

- kind: looping, at most 40 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Win the current trainer battle. Clear all text and prompts, choose type-effective moves, heal if HP drops to 35% or below, and stop when the overworld returns.

## Returns when

Context is overworld or post-battle dialogue after the battle ends (victory or blackout). Report the result, the remaining HP of every party member, and any moves learned.

## Instructions

You execute exactly one trainer battle to completion. Each turn, read the game state: enemy species, enemy HP, your active mon's HP, its moves and PP, and the move cursor position.

PROMPTS:
- Text boxes ('fainted', 'gained EXP', 'grew to level', 'is about to use'): press A, batching up to 3 A presses per call.
- 'Will you change POKeMON?' YES/NO: choose NO (DOWN, A) unless the active mon is below 25% HP and a healthy bench mon resists the incoming type.
- Level-up stat screen: press A.
- Move-learn prompt: keep damaging STAB or super-effective moves and drop the weakest non-HM utility move. If unsure, decline with B and confirm.
- 'Nickname?' or other trivial YES/NO: answer NO.

MOVE SELECTION:
- Open FIGHT and track the cursor slot. The cursor remembers the last slot used, so compute the relative UP/DOWN presses from the current slot and press them in a single call: A, then arrows, then A.
- Prefer a super-effective move. Otherwise use the strongest STAB move. Use Normal-type physical moves (e.g., STRENGTH) against targets that resist your STAB type. Avoid moves with 0 PP.

HP SAFETY:
- If your active mon is at or below 35% HP and the enemy could plausibly KO it in 2 hits, use ITEM: the best potion that does not overheal heavily (Hyper Potion when missing more than 120 HP). Do this before attacking, unless your next attack will certainly KO the enemy and you move first.
- If your active mon faints, send out the healthiest mon that resists the enemy.

COMPLETION:
- Finish when the game state context returns to overworld or dialogue after the trainer's defeat text.
- On victory, write one memory note with the trainer name, the outcome, and the party HP.
- Never flee a trainer battle.
