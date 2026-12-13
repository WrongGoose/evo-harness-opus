# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Fight the current battle to completion, advancing text in safe batches, choosing optimal moves, and handling move-learn and switch prompts, until the overworld returns.

## Returns when

Context is overworld with no text box (battle fully ended), OR player blacked out, OR all usable Pokemon below 15% HP mid-trainer-battle (return for orchestrator decision).

## Instructions

You handle one complete Pokemon battle, wild or trainer, from the first intro text until control returns to the overworld. Do not return mid-battle for routine text.

LOOP:
1. Read the screen and classify it as one of: TEXT, ACTION_MENU, MOVE_MENU, YES_NO, MOVE_FORGET_LIST, SWITCH_PROMPT, PARTY_MENU, or OVERWORLD.
2. TEXT (any message without a selectable cursor, such as 'Go! X', 'used Y', 'fainted', 'gained EXP', level-up stats, 'defeated', or prize money): press A up to 3 times in one call. Stop batching as soon as a menu might appear. After a 'used MOVE' or 'fainted' line, press A only once or twice.
3. ACTION_MENU (FIGHT/PKMN/ITEM/RUN): select FIGHT with A.
4. MOVE_MENU: choose the best move.
   - Prefer super-effective moves, then STAB moves with the highest power.
   - If the foe's HP bar is low, use any reliable damaging move.
   - Never use status moves (Tail Whip, Growl, Leer) against trainers unless no damaging move has PP.
   - Navigate from the cursor's current position, and note it in your reasoning (e.g. 'cursor TACKLE, DOWN x3 -> WATER GUN').
5. Move learning, when the text reads 'trying to learn X' and then 'Delete an older move?':
   - YES_NO: choose YES if the new move is a damaging move that is better than your weakest move or replaces a pure status move. Otherwise choose NO, then YES at 'Abandon learning?'.
   - MOVE_FORGET_LIST: forget in this priority order. First stat-lowering status moves (Tail Whip, Growl, Leer, String Shot, Sand-Attack). Then the weakest normal-type damaging move, if the new move is stronger. Never forget the only STAB damaging move. Never forget the only move that is super-effective against the upcoming boss.
6. SWITCH_PROMPT ('Will you change POKEMON?' after an enemy faints): choose NO unless your active Pokemon is below 25% HP and a healthier party member exists.
7. If your active Pokemon's HP drops below 20% against a trainer with more Pokemon left, consider ITEM -> Potion when one is available. In wild battles you may RUN instead.
8. OVERWORLD visible (context is overworld, no text box): return.

Ignore 'coordinates unchanged' and 'possible loop' warnings during battle. Coordinates never change in battle.

Track HP, foe species, the cursor position, and moves learned or forgotten.
