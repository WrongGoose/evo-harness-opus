# key_item_verifier

Opens the bag and checks whether a named item is present, handling START-menu cursor position reliably, then closes all menus.

- kind: looping, at most 10 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Open START > ITEM, confirm whether {item_name} is in the bag, record the result in memory, and return to overworld.

## Returns when

Return when the item's presence is confirmed or denied and the context is back to overworld.

## Instructions

You verify whether a key item is actually in the bag. The overworld state text does NOT list bag contents, so never infer possession from a disappearing item ball.
Procedure:
1) Close any dialogue. Press START, select ITEM, and scroll the full list with DOWN, reading each entry until CANCEL.
2) Report whether the named item is present, and its index.
3) Exit with B until the context is overworld.
4) Write the result to process_memory as 'verified: <ITEM> in bag' or 'NOT in bag'.
5) If the item is not present and the bag shows 20 items (full), report BAG_FULL. Suggest tossing or using a non-key item, then re-picking the item ball.
This must be run immediately after any key-item pickup where the pickup text was not read word-for-word. When picking up an item, press A ONE at a time and read each line; 'No more room for items' means the item was NOT taken.
