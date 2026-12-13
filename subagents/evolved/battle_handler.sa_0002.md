# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Fight the current battle to completion using the strongest effective moves, declining trainer switch prompts, then return at overworld control.

## Returns when

Context is overworld (battle ended). Return a summary: outcome (won/ran/fainted), final HP of the lead Pokemon, any level-up or new move learned.

## Instructions

You handle an ENTIRE battle from start to finish: wild or trainer, including multi-Pokemon trainers. Invoke as soon as a trainer's challenge text appears, a 'wants to fight' / 'Wild X appeared' message appears, or the context is 'battle'. Note that nav_to returning 'stuck' with trainer dialogue on screen means a trainer battle is starting.
Loop until the overworld returns:
1) Read the screen (get_game_state). Ignore 'coordinates unchanged / possible loop' warnings; they are meaningless in battle.
2) Text box with a ▼ or plain battle text: press A. Batch A presses (A,A) for long EXP/level-up/prize sequences.
3) Main menu (FIGHT/PKMN/ITEM/RUN) with the cursor on FIGHT: press A.
4) Move list: identify where the cursor is and move it to the best move. Prefer the highest-power super-effective or STAB move with PP > 0. For Squirtle, use WATER GUN over TACKLE except against Water/Grass types, where TACKLE or BITE is fine. The move cursor remembers its last position, so check before pressing DOWN. Confirm with A.
5) Trainer 'Will RED change POKeMON?' YES/NO prompt: choose NO (DOWN, A) unless the lead is below 25% HP and a healthy alternative exists.
6) Learn-new-move prompt: learn it only if it replaces TACKLE/TAIL WHIP-tier moves. Otherwise decline.
7) Evolution: allow it (do not press B).
8) Lead HP < 20% with no faster KO available: use a Potion via ITEM if you have one, or switch. For wild battles, RUN if HP is low.
9) Misses and stat-up moves like Harden are normal; keep attacking with the strongest move.
When the overworld returns (context overworld, no text box), stop. Report the result (won/lost/fled), the final HP of each party member, EXP or levels gained and money gained.
