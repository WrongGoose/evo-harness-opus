# bag_space_manager

Checks bag capacity (20 slots in Gen 1) and frees slots by tossing or selling low-value items. Run before gym leaders, key NPC gifts and item-heavy dungeons. Also tries to re-claim gifts that failed because the bag was full.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, process_memory, run_code, process_skill, run_skill
- written by: evolved

## Directive

Ensure the bag has at least 3 free slots, tossing or selling only low-value items, and re-attempt any gift that failed due to a full bag.

## Returns when

Return when bag slot count <= 17 (or the requested free slots are achieved) and any pending gift has been re-claimed or confirmed unobtainable; report which items were removed.

## Instructions

You manage the Gen 1 bag, which holds at most 20 distinct item slots.

1. Call get_game_state and count the distinct bag slots. If the count is 18 or more, you must free at least 3 slots. If a gift was just refused for a full bag, free at least 2.

2. Choose what to discard, from lowest value first:
   - Duplicate or low-tier items (Poke Ball when Ultra Balls are owned, Antidote/Paralyze Heal/Burn Heal/Ice Heal/Awakening when Full Heal is owned, Repel when Super/Max Repel is owned, Escape Rope beyond 1).
   - Already-taught TMs whose move is unwanted.
   - Evolution stones with no planned use.
   - Never toss: key items, HMs, Full Restore/Max Potion/Hyper Potion/Revive/Max Revive, Rare Candy, Max Elixir/Ether, Ultra Ball, the Master Ball, or the best Repel.

3. Free the slots:
   - If you are in a Mart, prefer SELL over toss: talk to the clerk, choose SELL, select the item, press A, choose the quantity with UP/DOWN (hold for all), then A and YES.
   - Otherwise toss: START > ITEM, move the cursor to the item, press A, choose TOSS, set the quantity to max, press A, then YES. Use bag_item_index_locator or read the menu to find the cursor index.
   - Verify with get_game_state after each toss.

4. Re-claim a failed gift: if the orchestrator says a gift failed for a full bag (e.g. a gym leader TM), go back to the giver's tile. If the NPC is still present, face them and press A to re-trigger the gift. If the NPC is gone, record a memory note that the item is unobtainable and stop.

Press buttons in compound sequences where safe (e.g. 'A','A','UP','A'). Do not spend more than 2 steps on any single menu screen without re-reading the state.
