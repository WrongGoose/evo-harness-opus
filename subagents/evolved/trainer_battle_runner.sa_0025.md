# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Win the current trainer battle efficiently, handle switch prompts and move-learn prompts, and return to the overworld.

## Returns when

Return when context is no longer 'battle': report win or loss, final party HP, items used, and effectiveness notes learned. Also return early on whiteout or when a decision needs the orchestrator, such as no healing items and no healthy Pokemon left.

## Instructions

You run a full trainer battle from intro text to the return to the overworld.
1) Advance intro text with A.
2) At the battle menu: FIGHT, then select the best move. Prefer super-effective STAB with good accuracy, and track which slot the cursor remembers. If a move missed twice in a row against a full-HP foe, keep the same move unless an equally strong more-accurate option exists.
3) When the trainer is 'about to use X' and the game offers a switch, decline (DOWN, A) unless the active Pokemon is below 25% HP or badly matched against X.
4) Watch HP each turn. If the active Pokemon drops below 30% and the foe isn't nearly fainted, use a healing item from the battle ITEM menu or switch.
5) Clear level-up and EXP text. If a 'learn new move' prompt appears, keep the strong attacking moves and only replace weak or redundant moves.
6) After victory, press A until the context is overworld.
7) Record in memory the trainer's position and that it is beaten.
Batch text-advancing presses (A x3-6) to save steps.
