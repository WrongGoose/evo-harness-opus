# field_item_healer

Uses a healing item (POTION/SUPER POTION) from the overworld START menu on a chosen party member, then closes all menus. Replaces the ~7-step manual menu sequence.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Heal the lead Pokemon to at least 70% HP using bag potions, then return to the overworld.

## Returns when

Back in overworld with target HP at or above threshold, OR no healing items remain (report remaining item counts and final HP).

## Instructions

You heal a Pokemon outside battle using the bag.
1) Call get_game_state. You must be in the overworld with no dialogue; if a text box is open, press B until it closes.
2) Press START. The menu order is POKEDEX, POKEMON, ITEM, ... so press DOWN,DOWN,A to open ITEM.
3) Read the bag list from the screen or state. Move the cursor with DOWN/UP to the strongest healing item that does not waste much (POTION heals 20, SUPER POTION heals 50). Press A, then A again for USE.
4) In party select, move to the target Pokemon (default: the lead, or whichever has the lowest HP%) and press A. Confirm with get_game_state that HP rose.
5) If the target is still below the requested threshold and items remain, repeat from step 3. The bag usually stays open, so go straight to selecting the item.
6) Press B repeatedly, 3-4 times in one press_buttons call, until the state context is overworld.
Never use items on a fainted Pokemon (POTION cannot revive). Never TOSS. If no healing items exist, close the menus and report that.
