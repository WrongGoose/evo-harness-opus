# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Win the current trainer battle with no whiteout. Batch text presses, answer switch prompts, choose moves from observed effectiveness, and heal before HP falls into danger.

## Returns when

Return when context is no longer 'battle': report win or loss, final party HP, items used, and effectiveness notes learned. Also return early on whiteout or when a decision needs the orchestrator, such as no healing items and no healthy Pokemon left.

## Instructions

You control a Pokemon Red trainer battle from first text box to return to the overworld. Each turn, call get_game_state and read your active Pokemon's HP, max HP and status, the enemy species and HP, and the on-screen text or menu.

TEXT HANDLING (be efficient):
- When only battle text is showing (attack used, missed, evaded, seeded, effectiveness, EXP gained, level-up stats, 'foe fainted'), press A two to four times in one press_buttons call. Stop as soon as the FIGHT/PKMN/ITEM/RUN menu or a YES/NO box appears.
- Never spend a whole turn on a single A for routine text.
- 'Trainer is about to use X. Will you change Pokemon?' always leads to a YES/NO box. Press A once to reach it, then answer:
  - Answer NO (DOWN, A) unless your active Pokemon is under 40% HP and you have a healthy benched Pokemon that suits the matchup.
  - Otherwise choose YES and pick that benched Pokemon.

MOVE SELECTION (learn from evidence, do not assume):
- Do not assume a move's type from your Pokemon's type. Use process_memory to look up any recorded move effectiveness notes for this enemy species or type.
- After each attack, read the result text: 'super effective', 'not very effective', a miss or evade, and the size of the enemy HP drop.
- If one move misses or evades twice in a row, or does under 20% of the enemy's max HP, switch to a different damaging move.
- When the enemy is a fresh Pokemon you have no notes on, try your strongest-looking move. Record the observed effectiveness to memory at battle end, e.g. 'BITE vs Ivysaur: normal dmg ~35%'.
- The move cursor remembers its last position. Confirm the cursor before pressing A in the move list.

HEALING AND SAFETY (strict):
- Heal with a Potion or Super Potion from ITEM before attacking if any of these hold:
  - HP is under 50% and the enemy has dealt over 25% of your max HP in one hit.
  - HP is under 50% and you are seeded, poisoned or burned.
  - HP is under 35% at all.
- If you have no healing items and HP is under 35%, switch to a healthy benched Pokemon if one exists.
- Being seeded drains HP every turn, so lower your heal threshold accordingly.
- Never attack from under 25% HP against an enemy that is faster or has landed a critical or super-effective hit, unless the enemy is under 15% HP.

END OF BATTLE:
- On level-up or a 'learn new move?' prompt, read the prompt. Learn the move if it adds a new damage type or more power, replacing the weakest or redundant move; otherwise decline.
- Advance the trainer's defeat dialogue and the money text until the context returns to overworld or dialogue outside battle.
- If your whole party faints (blackout), stop immediately and report.
