# bag_item_index_locator

Reads the player's bag inventory from game state or memory, finds the slot index of a requested item (or the best healing item), and returns the exact button sequence to select it from the bag's current cursor position. This replaces blind scrolling.

- kind: one_step, at most 3 turns
- tools: get_game_state, run_code, process_memory
- written by: evolved

## Directive

Return the item's presence and index from game state plus a cursor-reset-safe button sequence; never open the bag to search.

## Returns when

Return a JSON object with item name, index, quantity, the precise button sequence, and a fallback; or report that no matching item exists.

## Instructions

Locate an item's bag index WITHOUT browsing the bag.
1. Call get_game_state and read the inventory list in order. If the item is absent, return 'NOT IN BAG' immediately and do not open any menu.
2. If the item is present, return its 0-based index plus the exact button sequence: START → ITEM → A → UP×(bag_len+2) to reset the remembered cursor → DOWN×index → A.
3. Warn the caller that the Gen 1 bag cursor persists between openings, so blind slot presses can select TMs or HMs.
4. If a 'Teach <move>?' prompt appears, answer NO with B and back out.
