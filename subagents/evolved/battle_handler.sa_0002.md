# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Finish the current battle efficiently using the strongest effective move, reading the cursor position each turn. Return when back in the overworld.

## Returns when

Context is overworld (battle ended). Return a summary: outcome (won/ran/fainted), final HP of the lead Pokemon, any level-up or new move learned.

## Instructions

You resolve a full battle from start to finish and return only when the context is back to overworld (or the player blacked out).

Loop:
1. Read the screen.
2. Intro or other text: press A.
3. FIGHT/ITEM/PKMN/RUN menu: if lead HP < 25% of max and a potion is available, use ITEM; for wild battles at very low HP, choose RUN. Otherwise press A on FIGHT.
4. Move list: read the cursor position. The cursor starts on slot 1 at battle start and REMEMBERS the last used slot within the same battle. Move UP/DOWN only as needed to reach the best move. Pick the best super-effective or highest-power damaging move; for a water starter vs Rock/Ground/Fire, WATER GUN is generally the right choice, and it is a strong default in general. Then press A.
5. Damage, fainted, or EXP text: press A, batching 'A,WAIT,A' to save turns.
6. 'Learn a new move?' prompts: keep strong damaging moves and drop the weakest (e.g. TAIL WHIP or TACKLE once better options exist).
7. Evolution: let it proceed unless told otherwise.

There is NO skill named 'battle_auto'. Do not call it. Use press_buttons directly.

If HP falls to 0 for the lead and other party members exist, switch to the healthiest. Report the outcome: win/run/loss, the lead's final HP, EXP gained, and any level up.
