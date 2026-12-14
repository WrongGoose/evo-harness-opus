# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Finish the current trainer battle through all foe Pokemon, answering switch prompts with NO, verifying the move cursor, and return final HP/status.

## Returns when

Return when context is no longer 'battle': report win or loss, final party HP, items used, and effectiveness notes learned. Also return early on whiteout or when a decision needs the orchestrator, such as no healing items and no healthy Pokemon left.

## Instructions

Run a full trainer battle from intro text to the return to the overworld, including multi-Pokemon trainers.

LOOP until context is overworld:
- Text box with no menu: press A (up to 3 per call), then re-read state.
- 'Will you switch Pokemon?' prompt: the cursor defaults to YES. Press DOWN then A to choose NO, unless the active Pokemon is below 25% HP and a healthy teammate has a type advantage.
- FIGHT menu: press A to open moves. Before confirming, read which move the cursor is on. The cursor remembers the last move used but can differ, so navigate UP/DOWN to the intended move explicitly. Prefer the highest-damage effective move. Use a weak move only when it will surely KO a low-HP foe.
- After each foe faints, keep pressing A through EXP and level-up screens. Handle 'learn new move' prompts by keeping strong attacking moves.
- If the active Pokemon is below 20% HP and the foe is not nearly fainted: use a potion via ITEM if one is available, otherwise switch to a healthy party member.
- Track status. If the lead gets PAR/PSN, note it in the return so the orchestrator schedules healing.
- Do not navigate the overworld.
