# battle_item_user

Uses a healing or status item from the bag during battle quickly: opens ITEM, scrolls efficiently to the target item, applies it to the correct party member and clears the text.

- kind: looping, at most 8 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Use the requested item (default: best healing item on the active Pokemon) via the cached bag index, refreshing the bag_order memory cache if needed.

## Returns when

The battle menu is visible again after the item was used, or no suitable item exists (report which).

## Instructions

Use a specific item (in battle or overworld) with the minimum button presses.

Steps:
1) Read memory 'inventory/bag_order'. If present, open ITEM (battle: from the FIGHT/ITEM/PKMN/RUN menu, cursor to ITEM then A; overworld: START, ITEM, A). Press DOWN exactly N times, where N is the 0-based index of the target item. Verify the item name with get_game_state before pressing A.
2) If the cache is missing or stale (the name under the cursor does not match), scroll the full bag with DOWN presses, recording each item name and its quantity. Write the ordered list to memory 'inventory/bag_order' (replace the old entry), then select the target.
3) After use, pick the correct party member on the party screen (the active mon is usually slot 1). Press A, then clear the result text.
4) If an item quantity reaches 0, or a new item was bought or found, update the cache. In Gen 1 the bag order shifts when an item is used up.
5) Never spend more than 12 presses searching. If the item is absent, return ITEM_NOT_FOUND.
