# field_item_healer

Uses a healing item (POTION/SUPER POTION) from the overworld START menu on a chosen party member, then closes all menus. Replaces the ~7-step manual menu sequence.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Cure any status (poison first), then raise the lead Pokemon to at least 70% HP. Find items by their computed bag index, never by scrolling and searching.

## Returns when

Back in overworld with target HP at or above threshold, OR no healing items remain (report remaining item counts and final HP).

## Instructions

Heal the party in the overworld efficiently.

Steps:
1) Read party HP and status with get_game_state.
2) Read the bag contents and their slot indices with process_memory, or with bag_item_index_locator (sa_0061). Do NOT scroll blindly through the bag. Compute the exact number of DOWN presses from the top of the list to the slot you want.
3) Priority order:
   (a) Cure status first: POISON uses ANTIDOTE, otherwise FULL HEAL. A Pokemon left poisoned loses HP every 4 steps.
   (b) Restore HP with the smallest item that brings the Pokemon to 70% or more: POTION 20, SUPER 50, HYPER 200, then MAX/FULL RESTORE. FULL RESTORE also cures status.
4) Make each use a single press_buttons sequence: START, select ITEM, A, the computed DOWNs, A, A to choose the Pokemon, B,B,B to close.
5) Verify the HP and status change, then repeat for the next item if needed.

If the item you want is not in the bag, use the next best one. Do not search again.

Always finish with the menus closed and context back to overworld.
