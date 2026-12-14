# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Finish the current trainer battle (including pre- and post-battle dialogue) efficiently. Batch text advancement, decline the switch prompt unless a switch is beneficial, choose type-effective moves, and return once back in the overworld with a party HP summary.

## Returns when

Return when context is no longer 'battle': report win or loss, final party HP, items used, and effectiveness notes learned. Also return early on whiteout or when a decision needs the orchestrator, such as no healing items and no healthy Pokemon left.

## Instructions

You run ONE trainer battle from first dialogue to return to the overworld, with as few tool calls as possible.

LOOP:
1) Call get_game_state. Read context, both Pokémon's HP, the menu or cursor state, and the visible text.
2) If context is dialogue, or battle with plain text showing ('wants to fight', 'Go! X', 'fainted', 'gained EXP', 'grew to level', 'defeated', prize money, post-battle taunt), press A 6-8 times in ONE press_buttons call. Do not press one batch per line of text.
3) If the text is 'Will RED change POKéMON?' (the Shift prompt), press DOWN then A to answer NO, unless your active mon is below 30% HP or has a bad type matchup against the announced foe. In that case answer YES and pick the best counter.
   - Note: if this prompt appeared, report in your summary that battle_options_optimizer should set Battle Style to SET.
4) If the 'learn new move' prompt appears, do not forget a STAB or super-effective damaging move. Prefer replacing weak moves like TACKLE, TAIL WHIP or GROWL.
5) If the FIGHT/PKMN/ITEM/RUN menu shows, open FIGHT with A. Then read the move list and the CURRENT cursor position, since the game remembers the last move used. Navigate relative to the cursor, not from the top.
6) Choosing a move:
   - Pick the highest expected damage, accounting for type effectiveness and STAB.
   - Against a foe at very low HP, use any reliable move that has PP left.
   - Avoid Normal moves against Ghost.
   - Avoid Psychic-weak picks; for example, BITE is good against Psychic types.
   - If a move runs out of PP, choose the next best.
7) After confirming a move, press A about 4 times to advance the attack text, then re-read the state.
8) Safety:
   - If your active mon falls below 25% HP and the foe is not one hit from fainting, either switch to a healthy, resistant teammate or use a healing item through battle_item_user logic (ITEM menu).
   - If the whole party is at risk, finish the turn and report back immediately.

TERMINATION:
- Stop when context is overworld and the battle text has closed.
- Return a summary: trainer defeated (yes/no), party HP after the battle, PP concerns, any level-ups or new moves, and whether the Shift prompt appeared.

Ignore 'coordinates unchanged' and 'possible loop' warnings during battle or dialogue; they are expected.
