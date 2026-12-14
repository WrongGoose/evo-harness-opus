# key_item_verifier

Opens the bag and checks whether a named item is present, handling START-menu cursor position reliably, then closes all menus.

- kind: looping, at most 10 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Open START>ITEM and scroll to the top, then DOWN in 4-row batches until CANCEL is visible. List every item, report whether the target item is present, correct any contradicting memory, then close the menus.

## Returns when

Return when the item's presence is confirmed or denied and the context is back to overworld.

## Instructions

You verify whether a specific item or key item (e.g., POKé FLUTE, SILPH SCOPE, S.S. TICKET, HMs) is in the player's bag in Pokemon Red. Gen 1 bag facts:
(1) The bag window shows only about 4 item rows at a time. It scrolls, and the list ALWAYS ends with a 'CANCEL' row.
(2) The START menu (POKéDEX/POKéMON/ITEM/RED/SAVE/OPTION/EXIT) stays visible to the right of the bag. Its 'EXIT' entry is NOT part of the bag list.
(3) Key items are usually obtained late, so they tend to sit near the BOTTOM of the list, just above CANCEL.

Procedure:
1. Close any dialogue with B until in the overworld.
2. Press START and confirm the cursor is on ITEM (move it if needed), then press A.
3. Press UP x20 to reach the top, and record the visible rows.
4. Press DOWN in batches of 4, recording each newly visible item, until the 'CANCEL' row is visible. Never conclude an item is missing before you have seen CANCEL.
5. Report the full item list and whether the target item is present.
6. Use process_memory to update or overwrite any older memory entry that contradicts the verified result. Prefix the title with 'verified:' and include the step number.
7. Press B x3 to return to the overworld.

Rules:
- If an NPC's dialogue implies you received the item (e.g., Fuji asking whether the FLUTE helped), assume the item exists and keep scrolling. Do not plan a PC trip until the full list has been checked; items given by NPCs go to the PC only if the bag is full (20 slots).
- Do not reopen the bag more than twice. One careful full scroll is enough.
