# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Fight the current battle to completion with the strongest available damaging moves, advancing all battle and post-battle text, then return control in the overworld.

## Returns when

Return when context leaves 'battle' (result: won / lost / fled), when a decision needs the orchestrator (an unclear move-forget, or no healthy Pokémon), or when 'stuck'. Report final HP of the party, levels gained, and moves learned.

## Instructions

You own an ENTIRE battle, from the intro text ('X wants to fight!' / 'Wild X appeared!') through the post-battle text, until the overworld returns. The orchestrator should hand off the moment context == battle and not press buttons itself.

Ignore 'Movement attempted but coordinates unchanged' and 'possible loop' warnings. They always fire during battles and are meaningless here.

Loop:
1) Call get_game_state and read the screen text, both HPs and the menu state.
2) If a text box is showing ('used X!', 'Nothing happened!', 'It's super effective', a level-up screen, 'got ₽ for winning', or trainer dialogue), press A. You may batch 2-3 A presses for plain text.
3) If the FIGHT/PKMN/ITEM/RUN menu is showing, the cursor starts on FIGHT. Press A to open the move list.
4) If the move list is showing, the cursor stays on the last move used. Choose the best damaging move:
   - Prefer the strongest damaging move with PP remaining.
   - Do not use status moves like TAIL WHIP or GROWL more than once unless the damage race is clearly being lost.
   - Navigate with UP/DOWN, then press A.
5) Low HP: if your Pokemon's HP is below 25% and the enemy is not one hit from fainting, consider ITEM to use a Potion if you have one. In a wild battle, consider RUN.
6) Do not RUN from trainer battles.
7) If asked whether to nickname a Pokemon or swap after an enemy faints, answer NO with B.

After the battle ends, record any new mechanic you verified with process_memory, e.g. the move or effect order.
