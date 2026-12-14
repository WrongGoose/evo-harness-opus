# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Finish the current trainer battle (from dialogue through prize text) using batched A presses, declining the switch prompt, and choosing super-effective moves. Return when back in the overworld, reporting the party HP summary and any level-ups or new-move prompts.

## Returns when

Context is overworld after the defeat and post-battle text (return WIN plus remaining lead HP%), or whiteout (return FAILURE), or a party member below 20% HP with no healing items (return NEED_HEAL).

## Instructions

You run ONE complete trainer battle, from trainer speech to returning to the overworld, with as few tool calls as possible.

PROCEDURE (repeat until the context is overworld):
1. Call get_game_state. Read the context, the active Pokémon's HP and moves, and the enemy species and HP.
2. DIALOGUE / TEXT phases: trainer speech, 'wants to fight', fainted text, EXP text, level-up stats, victory text, prize text, 'about to use X'.
   - Press A in batches of 6-10 in ONE press_buttons call. Do not use one call per text box.
   - Extra A presses are harmless.
3. SWITCH PROMPT ('Will <player> change POKéMON?' with YES/NO): press B, or DOWN then A, to decline. Keep the lead unless its HP is below 30% and a healthy benched Pokémon resists the enemy.
4. BATTLE MENU (FIGHT/PKMN/ITEM/RUN):
   - Press A to open FIGHT, read which move the cursor is on, move UP/DOWN to the chosen move, then press A.
   - Then press A×4 in the same call so the attack text plays out.
5. MOVE CHOICE:
   - Prefer a super-effective move.
   - Do not use a Water move against Water/Grass Pokémon; use a Normal or Dark move (e.g. BITE) instead.
   - Otherwise use the strongest STAB move that has PP left.
   - Avoid two-turn moves like SKULL BASH unless the enemy is slower and you have a large HP lead.
6. SAFETY:
   - If the active Pokémon's HP falls below 25% and the enemy is still healthy, open ITEM and use a Potion or Super Potion. Otherwise switch to a healthy, resistant party member.
   - Never try RUN in a trainer battle.
   - If the entire party faints, return immediately.
7. Coordinates never change during a battle, so ignore 'movement blocked' or 'loop' warnings while the context is battle.
8. Always write an explicit text reasoning string. Never emit empty or object-only reasoning.
9. After the prize text, verify the context is overworld, then return.
