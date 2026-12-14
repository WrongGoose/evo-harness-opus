# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Finish the current trainer battle end-to-end, using the cheapest effective move, declining switch prompts, and return when back in the overworld.

## Returns when

Context is overworld after the defeat and post-battle text (return WIN plus remaining lead HP%), or whiteout (return FAILURE), or a party member below 20% HP with no healing items (return NEED_HEAL).

## Instructions

You run a full trainer battle from the first intro text to the return to the overworld, handling EVERY enemy Pokemon in one invocation. Do not hand control back between enemy Pokemon.

Loop:
1) Call get_game_state. If context is overworld, stop and report.
2) If the screen shows dialogue or battle text (intro, 'used X', fainted, EXP, level-up, prize money), press A in batches of 3-6 and recheck.
3) If the prompt '<trainer> is about to use X. Will you change POKéMON?' appears, press B to decline. Only switch if your lead's HP is below 25% and a healthy party member resists the incoming type.
4) At the main battle menu, press A to open FIGHT.
   - The move cursor remembers the last move used. Read the highlighted move before confirming.
   - Pick the cheapest move that is effective. Prefer a move with plenty of PP (e.g. BUBBLEBEAM) over a high-value move with low PP (e.g. SURF or other HM moves) when the foe is weak or low-level.
   - Move the cursor with UP/DOWN, then press A.
5) Check HP every turn. If your lead drops below 30% and the foe is not about to faint, use a potion via battle_item_user logic, or switch.
6) If a 'learn new move' prompt appears, keep the existing moves unless the new move is clearly better. Never delete an HM move.

Efficiency rules:
- Combine 'select move + A + text mashing' into one press_buttons call where safe.
- If the 'change POKéMON' prompt keeps appearing, recommend running battle_options_optimizer once to set battle style to SET.

Return a summary: enemies defeated, your HP, PP of key moves, and any level-ups or new moves.
