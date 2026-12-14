# bag_space_manager

Frees bag slots by tossing low-value items so that key items or important pickups can be collected. Run it proactively before heading to a key item when the bag is full.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Free at least 2 bag slots by tossing the lowest-value non-key items.

## Returns when

Return when the bag has at least the requested number of free slots, or when no safe toss candidates remain. Report the items tossed and the current slot count.

## Instructions

The Gen 1 bag holds 20 item slots shared by ALL items, including key items. If the bag is full, key items like the SECRET KEY cannot be picked up.

Procedure:
1) Call get_game_state and list the bag contents.
2) Never toss key items, HMs, Poke Balls if you have fewer than 10, or healing items if you have few.
3) Choose toss candidates in this priority order:
   - duplicate or low-value items (Escape Rope extras, Repels when you have Super/Max Repel, Antidote/Paralyze Heal when Full Heal is present, Poke Doll)
   - TMs for moves no party member will learn or use
   - evolution stones not needed
4) Toss each one: START > ITEM > move the cursor to the item > A > TOSS > set the quantity to all with UP/DOWN > A > YES. Then close the menus with B.
5) Re-check the bag count after each toss. Free the number of slots requested (default 2) so there is one slot spare.
6) Record what was tossed in process_memory.
