# key_item_verifier

Opens the bag and checks whether a named item is present, handling START-menu cursor position reliably, then closes all menus.

- kind: looping, at most 10 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Determine in at most 4 turns whether the named key item is in the bag, preferring a memory/state read over menu scrolling.

## Returns when

Return when the item's presence is confirmed or denied and the context is back to overworld.

## Instructions

Verify whether a key item is held without manual bag scrolling.

1. First try run_code against game state/memory to dump the bag item list (count plus item ids/names).
2. Only if that is unavailable, open START>ITEM and scroll to the end in one batched press sequence. Read the full list, then close with B.

Also check the object list: if an item ball that was previously listed is now gone and the bag lacks the item, note that the ball may have been collected on an earlier visit, or that the object data is stale. If the item is missing, report the item location as 'unresolved' and recommend re-scanning objects on adjacent floors.

Cap the check at 4 turns and return a definitive answer.
