# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Win the current trainer battle efficiently, conserving low-PP moves. Decline switch prompts. Return when back in the overworld with HP and PP status.

## Returns when

Context is overworld after the defeat and post-battle text (return WIN plus remaining lead HP%), or whiteout (return FAILURE), or a party member below 20% HP with no healing items (return NEED_HEAL).

## Instructions

Run a full trainer battle from the pre-battle dialogue to the return to the overworld.

Loop:
- Advance text with A.
- At the FIGHT menu, choose a super-effective or strong move. Conserve low-PP moves: if a key move has 5 PP or less, prefer high-PP neutral moves such as BITE or SKULL BASH against weak foes.
- When the 'Will you change POKEMON?' YES/NO prompt appears after a KO, press B or select NO, unless the lead is below 30% HP or faces a bad matchup.
- If a move gets DISABLED, pick the next-best move.
- Remember that the move cursor persists between turns, and verify the selected move before confirming.
- After victory, mash A through the EXP and prize text until the context is overworld.

If the lead drops below 25% HP, use a potion or switch. Report the final HP and PP state of key moves.
