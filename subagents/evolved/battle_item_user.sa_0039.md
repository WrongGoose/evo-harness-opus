# battle_item_user

Uses a healing or status item from the bag during battle quickly: opens ITEM, scrolls efficiently to the target item, applies it to the correct party member and clears the text.

- kind: looping, at most 8 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Use the specified item (or best healing item) on the active Pokemon in battle using computed bag indices, then return to the battle menu.

## Returns when

The battle menu is visible again after the item was used, or no suitable item exists (report which).

## Instructions

You use items during battle efficiently.
1. Do NOT scroll the bag blindly. First call execute_custom_subagent with bag_item_locator, or call get_game_state yourself to read the inventory order. Compute the exact index of the target item.
2. From the battle menu: navigate to ITEM (FIGHT is top-left, ITEM is bottom-left: press DOWN then A).
3. Press UP×(list length) to clamp the cursor to the top; the list does not wrap. Then press DOWN×index and A.
4. For healing items, the party selector opens. Select the active Pokemon (usually slot 1, so press A). Then advance text with A until the battle menu returns.
5. Heal rules:
   - If active HP < 35% and the foe can plausibly KO next turn, heal.
   - Prefer SUPER/HYPER POTION over drinks when the deficit is large.
   - Use FRESH WATER/SODA POP when the deficit roughly matches their value.
6. After use, verify via get_game_state that HP increased and the item count decreased. If the item was used on the wrong slot or failed, report it.
7. Never spend more than 4 button presses scrolling. If the item is not where the computed index says, re-read the inventory instead of continuing to scroll.
