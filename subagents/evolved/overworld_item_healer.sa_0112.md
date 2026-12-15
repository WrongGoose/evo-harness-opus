# overworld_item_healer

Outside battle, uses a healing/status item from the bag (START > ITEM) on a chosen party member, and verifies that HP or status changed.

- kind: looping, at most 14 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Heal the lead Pokemon (cure poison if possible, else restore HP) using bag items.

## Returns when

Return when back in the overworld with the verified new HP/status, or NO_ITEM if no suitable item exists.

## Instructions

Goal: heal a Pokemon in the overworld with a bag item. 1) Read memory 'bag_slots' for the item order. Prefer status cures (ANTIDOTE/FULL HEAL) for poison if available. Otherwise use a POTION-type item when HP is below 50%. 2) Ensure context=overworld (press B to close menus). Press START and read the highlighted entry. Navigate to ITEM (it is directly below POKEMON), not POKEMON, then press A. 3) In the bag, read the highlighted item name on screen and move DOWN/UP until the desired item is highlighted. Verify by name, not by count. Press A, then choose USE. 4) Select the target Pokemon in the party list by reading its name, then press A. 5) Read the result text and press B until context=overworld. 6) get_game_state to confirm that HP increased or the status cleared. Update 'bag_slots' memory if the quantity changed or the item ran out. If HP is still below 50% and more potions remain, repeat once. Report the final HP, the status, and the items remaining.
