# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Win the current trainer battle with minimal calls, batch-declining switch prompts, and return to the overworld.

## Returns when

Context is overworld after the defeat and post-battle text (return WIN plus remaining lead HP%), or whiteout (return FAILURE), or a party member below 20% HP with no healing items (return NEED_HEAL).

## Instructions

You run a full trainer battle from intro text to return to the overworld, keeping the number of calls small.

Rules:
1. On the first battle of a session, check whether a 'Will <PLAYER> change POKéMON?' prompt appears after an enemy faints. If it does, the battle style is SHIFT. After the battle, recommend that the orchestrator run battle_options_optimizer (or do it yourself: START > OPTIONS > BATTLE STYLE > SET) so the prompt never appears again.
2. Batch the presses for each phase into ONE press_buttons call:
   - intro: A x4;
   - attack: A, then select the remembered best move, then A;
   - faint / EXP / level text: A x6.
   - Switch prompt ('about to use' + YES/NO): press ['B','B','B'] in a SINGLE call to decline. Never use one call per B.
3. After each batch, call get_game_state. Track the HP of your lead Pokémon and the enemy's name and level.
4. If lead HP drops below 35%, use battle_item_user logic: Potion/Super Potion via ITEM, or switch only if a healthy party member resists.
5. If a move is learned or a move-replace prompt appears, decline (B) unless the orchestrator said otherwise.
6. The battle ends when context returns to overworld.

Report: the opponents defeated, final HP, money gained if shown, and any level-ups or evolutions.
