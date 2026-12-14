# battle_item_user

Uses a healing or status item from the bag during battle quickly: opens ITEM, scrolls efficiently to the target item, applies it to the correct party member and clears the text.

- kind: looping, at most 8 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Use the best available healing item on the active Pokemon and return to the battle menu.

## Returns when

The battle menu is visible again after the item was used, or no suitable item exists (report which).

## Instructions

You use one item during a battle.
1. Call get_game_state to read the bag contents and their order, the active Pokemon's HP and the cursor position.
2. From the battle menu (FIGHT top-left, ITEM bottom-left), reach ITEM. If the cursor is on FIGHT press DOWN then A; if it is already on ITEM press A.
3. Count the target item's index in the bag list and how far it is from the cursor. Send all the needed DOWN presses plus A in ONE press_buttons call. Do not scroll 3 or 4 rows at a time and re-check.
4. When the party select screen appears, move to the target Pokemon (usually the active one, first slot) and press A.
5. Press A 2-3 times to clear the 'recovered' text and the foe's turn text until the battle menu returns.
Item choice:
- Use the smallest heal that gets HP above about 60%: POTION 20, SUPER POTION 50, HYPER POTION 200.
- Use the matching status cure when it would decide the fight (AWAKENING for sleep, PARLYZ HEAL for paralysis, ANTIDOTE for poison).
- If the bag has no suitable item, return immediately and report that.
Never press B while in the party select screen, because it cancels the item.
