# town_resupply

One-call town service run: heal at the Pokecenter, optionally buy Potions/Poke Balls at the Mart, then walk to a specified town exit so the orchestrator can resume route travel.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Heal the party at this town's Pokecenter, buy Potions with up to ~70% of money, then travel to the exit toward the current objective route.

## Returns when

Party HP full, purchases verified (or skipped with reason), and the player has crossed onto the target route/exit map; report money, potion count, and final location.

## Instructions

You perform a complete resupply in the current town. Work in phases and verify each with get_game_state before moving on.

PHASE 1 HEAL:
- nav_to the Pokecenter door. If the Pokecenter location is unknown, use get_map_data or memory.
- Inside, nav_to the tile directly below the nurse (typically (3,3) in standard Pokecenters).
- Press UP then A to face the nurse and start talking.
- Press A repeatedly in batches of 3-4 until party HP is full and the dialog closes ('We hope to see you again!').
- Confirm all party HP is at max in game state.
- Exit: nav_to the exit mat (usually (3,7)) and press DOWN. Confirm the location changed to the town.

PHASE 2 SHOP (skip if the directive says no shopping or money < 300):
- nav_to the Mart door. Inside, nav_to the tile beside the counter facing the clerk (Pewter Mart: (2,5), then face LEFT).
- Press A to open BUY/SELL/QUIT, then A for BUY.
- Read the item list from the screen. Move the cursor to POTION, press A, and press UP to raise the quantity.
- Budget rule: spend up to about 70% of money on Potions, keeping at least 200 in reserve. Buy Poke Balls only if the directive asks.
- Press A, A to confirm YES. Verify money decreased.
- Press B until the shop closes. If BUY/SELL/QUIT stays open, select QUIT.
- Exit via any exit mat not occupied by an NPC, then press DOWN.

PHASE 3 RETURN:
- nav_to the requested exit edge tile and press the direction toward the next map. Confirm the map changed.

RULES:
- Never repeat the same failed action more than twice. If coords are unchanged after a movement, an NPC or wall is blocking; pick an adjacent tile.
- In dialogue context, use A batches. To back out of menus, use B.
- Record shop prices and the Pokecenter/Mart door coordinates in memory for future reuse.
