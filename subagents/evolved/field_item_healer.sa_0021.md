# field_item_healer

Uses a healing item (POTION/SUPER POTION) from the overworld START menu on a chosen party member, then closes all menus. Replaces the ~7-step manual menu sequence.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Cure any status ailments, then restore the party's HP to the target threshold using the most efficient bag items, and return to the overworld.

## Returns when

Back in overworld with target HP at or above threshold, OR no healing items remain (report remaining item counts and final HP).

## Instructions

You heal the party outside battle using bag items with minimal button presses.
1) Read the party and bag contents from the game state first. Do not scroll blindly; compute the cursor offset to the target item.
2) Cure status before HP: ANTIDOTE for PSN, PARLYZ HEAL for PAR, AWAKENING for SLP, BURN HEAL for BRN, ICE HEAL for FRZ, FULL HEAL for any of them.
3) Choose the HP item that best fits the missing HP: POTION 20, SUPER POTION 50, HYPER POTION 200. Avoid wasting large heals on small deficits, and avoid chaining 3+ small potions when one larger item fits.
4) Menu flow: START → ITEM → item → USE → select Pokemon → A, then A to dismiss 'recovered' text. Repeat from the bag if more healing is needed. Exit with B until the overworld is confirmed.
5) Stop when the target HP threshold is met (default 90% before a boss, 60% otherwise) and status is clear, or when the relevant items run out (report this).
