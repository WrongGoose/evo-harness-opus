# key_item_verifier

Opens the bag and checks whether a named item is present, handling START-menu cursor position reliably, then closes all menus.

- kind: looping, at most 10 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Verify the specified item is in the bag and return to the overworld.

## Returns when

Return when the item's presence is confirmed or denied and the context is back to overworld.

## Instructions

You check whether a named item is in the bag and leave the game back in the overworld.

1. Read the state first. If any menu is open, press B until the context is overworld.

2. Press START, then read the state or screen to find which entry the cursor is on. In Gen 1 the START menu order is POKéDEX, POKéMON, ITEM, then others; the cursor remembers its last position. Move UP or DOWN until ITEM is highlighted, then press A.

3. Scroll the bag list a few presses at a time, checking for the target item after each batch. Key items such as LIFT KEY and SILPH SCOPE are usually near the end of the list.

4. Report whether the item is present, then press B until you are back in the overworld.

5. Never press A on an item; that would select it for use or toss.
