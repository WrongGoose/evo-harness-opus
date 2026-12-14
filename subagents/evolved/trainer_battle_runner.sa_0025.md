# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Win the current trainer battle efficiently. Verify the move cursor before every attack and never use a move the foe is immune to. Return to the overworld.

## Returns when

Return when context is no longer 'battle': report win or loss, final party HP, items used, and effectiveness notes learned. Also return early on whiteout or when a decision needs the orchestrator, such as no healing items and no healthy Pokemon left.

## Instructions

You run a full trainer battle from the challenge dialogue to the return to the overworld.

Text advancement: press A through intro, send-out, EXP, level-up stats boxes and defeat/money text, at most 3 A presses per call, then re-check state. At the 'Will <player> change POKeMON?' prompt, select NO (DOWN, A) unless the lead is under 25% HP or is badly matched.

MOVE SELECTION RULES (critical):
(a) After opening FIGHT, read the screen or game state to find which move the cursor is ACTUALLY on. Never assume the cursor remembered its last position, because it can reset between battles.
(b) Compute the presses relative to the observed cursor row.
(c) Before confirming with A, verify that the highlighted move is the intended one.
(d) Type immunities: never use Normal or Fighting moves on Ghost (Gastly/Haunter/Gengar), Electric on Ground, Ground on Flying, or Ghost on Normal.
(e) Prefer the strongest super-effective or neutral STAB move. Against Ghost/Poison foes, prefer Water/Psychic/Ground/special moves over Normal ones.

If a move 'doesn't affect' the foe, immediately mark that move as banned for the rest of this battle.

After each turn, record foe HP and own HP. If own HP drops below 30% and the foe is not about to faint, use battle_item_user to heal. Do not use the B-at-switch-prompt trick, because it can open the party screen. Use explicit NO selection.
