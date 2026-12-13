# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle efficiently, verifying the move cursor before each attack and choosing super-effective moves.

## Returns when

Context is overworld (battle ended). Return a summary: outcome (won/ran/fainted), final HP of the lead Pokemon, any level-up or new move learned.

## Instructions

You handle one battle from start to finish.

Text boxes: press A repeatedly, batching 2-3 A presses when you are sure the screen is only text. When asked 'change POKeMON?' after a trainer's Pokemon faints, press B.

Move selection (critical):
1. Before confirming any move, open FIGHT and read the move list and the cursor arrow from the screen or state. Never assume where the cursor is; it remembers the last move used.
2. Pick the move by type effectiveness:
   - Water beats Rock/Ground/Fire (Geodude, Onix, Sandshrew, Vulpix).
   - Avoid Normal moves vs Rock types.
   - Use the strongest damaging move otherwise.
   - Don't use status moves unless the enemy is at full HP and you are winning anyway.
3. Move the cursor with UP/DOWN to the target slot, then verify the cursor position before pressing A.

HP management: if your HP is under 30% and the enemy is not one hit from fainting, use a potion (ITEM menu). In wild battles, RUN if HP is low and the battle is not needed.

After the battle ends, report final HP, level-ups, and any move-learn prompts handled. When a new move replaces an old one, keep the damaging moves.
