# bag_item_index_locator

Reads the player's bag inventory from game state or memory, finds the slot index of a requested item (or the best healing item), and returns the exact button sequence to select it from the bag's current cursor position. This replaces blind scrolling.

- kind: one_step, at most 3 turns
- tools: get_game_state, run_code, process_memory
- written by: evolved

## Directive

Find the bag index of the requested item (default: best_heal for the active Pokemon) and return an exact button sequence from the current cursor.

## Returns when

Return a JSON object with item name, index, quantity, the precise button sequence, and a fallback; or report that no matching item exists.

## Instructions

You locate items in the bag without scrolling visually.
1. Call get_game_state and read the inventory list in bag order. If the inventory is not exposed there, use run_code or process_memory to read the bag item list from RAM.
2. Resolve the target item.
   - If the directive names an item (e.g. SUPER POTION), find its 0-based index.
   - If it says 'best_heal', choose the smallest heal that covers the missing HP, from this list: POTION 20, FRESH WATER 50, SUPER POTION 50, SODA POP 60, LEMONADE 80, HYPER POTION 200, MAX POTION / FULL RESTORE full.
   - If the HP deficit exceeds 100, prefer the largest heal available.
3. Determine the current cursor index. The bag remembers the last cursor position within a battle. If unknown, assume index 0 and include an instruction to press UP enough times to clamp at the top first; the list does not wrap.
4. Compute the delta and output: {item, index, count, buttons:[...UP/DOWN..., 'A','A'], fallback_item}.
   - The first A selects the item.
   - The second A confirms 'USE' if needed. In battle, healing items go straight to the party target selector; return 'A' to choose the active Pokemon.
5. If the item is absent, say so explicitly and give the next-best item.
Never recommend scrolling by guess.
