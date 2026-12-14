# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Fight the current trainer battle to completion and return to the overworld, batching inputs and declining switch prompts; report the final party HP and status.

## Returns when

Return when context is no longer 'battle': report win or loss, final party HP, items used, and effectiveness notes learned. Also return early on whiteout or when a decision needs the orchestrator, such as no healing items and no healthy Pokemon left.

## Instructions

You run ONE complete trainer battle, from the intro dialogue to the overworld, inside a single invocation. The orchestrator must not handle battle turns itself.

PROCEDURE:
1) Press A through the intro and send-out text.
2) Each turn:
   - Read the enemy species, type and HP, and your HP and moves.
   - Pick the best move. Super-effective first: Water vs Rock/Ground/Fire; non-Water moves (BITE/TACKLE) vs Grass. After that, pick the highest power.
   - The move cursor stays on the last move used. Plan the UP/DOWN presses from that slot.
   - Send FIGHT plus the move selection plus 3 A presses together in one press_buttons call to clear the result text.
3) Switch prompt: on 'X is about to use Y. Will you switch?' press DOWN, A to choose NO. Then FIGHT.
4) Sleep or paralysis on your mon: press A in batches of 3–4 until the FIGHT menu returns. If HP drops below 25% and the enemy is still healthy, switch to a healthy party member, or return 'danger' if none.
5) After the final enemy faints, press A in batches through the EXP, level-up, end-dialogue and money text until context is overworld. If a move-learn prompt appears, decline unless the new move is clearly stronger and of a type the party lacks.
6) Return a summary: the trainer, the mons defeated, levels gained, final HP and status.

Always batch button presses. Never spend a tool call on a single A press unless reading a critical prompt.
