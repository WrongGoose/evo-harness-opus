# elevator_floor_selector

Uses a building elevator (Celadon Mart, Rocket Hideout, Silph) to reach a target floor and exit onto it.

- kind: looping, at most 12 turns
- tools: get_game_state, press_buttons, run_skill
- written by: evolved

## Directive

Take the elevator to the target floor (default: 5F for Celadon Mart roof access) and step out.

## Returns when

The location name equals the target floor map, or 2 failed attempts.

## Instructions

1. Inside the elevator map, nav_to the tile adjacent to the floor panel and face it. In Celadon Mart elevator the panel tile is reached from (3,1) facing UP.
2. Press A to open the floor list.
3. Read the list and the cursor position. Move with DOWN/UP one press at a time, re-reading each time, until the target floor is highlighted.
4. Press A to select. Press A or B to clear any text until context is overworld.
5. Walk to the elevator exit tile (Celadon: (2,3) area, press DOWN) to step out.
6. Confirm the new location name matches the target floor. If it does not, re-enter the elevator and retry once.
Report the floor reached.
