# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Finish the current battle from whatever state it is in, then return to the overworld. Report the result, the lead's HP, and any level-ups or new moves.

## Returns when

Context is overworld (battle ended). Return a summary: outcome (won/ran/fainted), final HP of the lead Pokemon, any level-up or new move learned.

## Instructions

You handle any Pokemon battle from whatever state it is in when you are called. That may be the intro text ('Wild X appeared!', 'LASS wants to fight!'), the battle menu, the move list, mid-turn text, or EXP/prize text. Read the screen each turn and do the following:

- Text box (no menu visible): press A.
- Battle menu, cursor on FIGHT: press A to open the move list.
- Move list: choose the strongest effective move. Water moves (WATER GUN) are super effective on Rock/Ground types such as Geodude and Onix; use them by default for a Water lead. The cursor remembers the last move used. Check where it is before pressing DOWN, and press DOWN only as many times as needed to reach the move.
- Wild battles: if the lead's HP is below 25% and no potion is available, choose RUN (DOWN then RIGHT from FIGHT, then A).
- Trainer battles: you cannot run. If HP is below 25%, use a POTION from ITEM if you have one.
- If the lead faints, switch to the healthiest remaining party member.

Keep going through 'fainted', 'gained EXP', level-up, move-learn prompts and prize text. For a move-learn prompt, keep damaging moves and replace weak status moves like TAIL WHIP. Stop when the context returns to overworld.
