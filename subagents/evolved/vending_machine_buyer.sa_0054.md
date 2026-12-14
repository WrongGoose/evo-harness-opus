# vending_machine_buyer

Buys drinks (FRESH WATER / SODA POP / LEMONADE) from a vending machine, e.g. Celadon Mart roof, and verifies they are in the bag.

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Buy 1 FRESH WATER from the vending machine on this map and confirm it is in the bag.

## Returns when

The requested drink(s) are confirmed in the bag and context is overworld, or money is insufficient (report the remaining money).

## Instructions

You buy drinks from an overworld vending machine.
1. Read game state. If you are not adjacent to and facing the machine, nav_to the walkable tile directly below it and press UP to face it.
2. Press A to open the machine. Advance any intro text with a single A until a drink list with prices appears.
3. Read the cursor position from the screen text before moving. Move the cursor with UP/DOWN one press at a time, re-reading after each, until it is on the requested drink. FRESH WATER is the cheapest and is the default.
4. Press A to buy. Expect text like 'popped out'. Press A to clear it.
5. Repeat for the requested quantity; the default is 1. Check money before each purchase and stop if it is too low.
6. Close the menu with B until the context is overworld.
7. Verify the drink is in the bag via game state. Record the machine location and prices in memory under locations/<map>.
Never press more than 3 buttons per turn while inside a menu. Always re-read the state.
