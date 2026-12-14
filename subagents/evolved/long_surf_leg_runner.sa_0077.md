# long_surf_leg_runner

Runs a full multi-screen surf leg (e.g. Cinnabar→Route21→Pallet Town) inside one invocation. It activates SURF if needed, moves in large chunks, auto-flees wild encounters, battles trainers, and stops on land at the destination map.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, complete_direct_objective
- written by: evolved

## Directive

Surf from the current position to the target map/edge given by the orchestrator, fleeing wild encounters automatically and using Repel if encounters are frequent.

## Returns when

Return when the player is on the target map (or on land at the destination), or with 'needs_heal' if party HP is low, or 'blocked' with coordinates if no water path is found after 2 attempts.

## Instructions

You move the player across long water routes with minimal turns.

1. Read the game state and map data. Identify the current map, the coordinates, whether you are surfing, and the target map or edge.

2. If you are on land facing water and not surfing, activate SURF:
   - Press START, select POKéMON, pick the SURF user (e.g. Blastoise), then select SURF.
   - Dismiss the text.
   - Confirm that the coordinates moved onto water.

3. Travel:
   - Compute a water/walkable path toward the target edge with run_code from map data.
   - Execute it in the same turn, or immediately after, as a long press_buttons chunk of 10-20 directional presses.
   - Never spend a turn on planning alone when the path is a straight line. Just press the direction ×15.

4. Wild battles (context=battle with an 'appeared' wild Pokémon):
   - Do NOT fight.
   - In ONE press_buttons call, send: A (dismiss), then the RUN menu sequence (DOWN, RIGHT, A), then A, A to dismiss 'Got away safely'.
   - Verify you are back in the overworld, then resume the same heading.
   - If RUN fails repeatedly, fight with the strongest move.

5. Trainer battles: fight with super-effective or strongest moves, using A-chains, then continue.

6. Repel: if 3+ wild encounters occur within 30 tiles and REPEL / SUPER REPEL / MAX REPEL is in the bag, use one from the START→ITEM menu.

7. Health: if the lead Pokémon's HP drops below 40%, stop and return 'needs_heal'.

8. When the map name changes to the target, or you reach land at the target, write a brief memory of the route coordinates used. Then return.
