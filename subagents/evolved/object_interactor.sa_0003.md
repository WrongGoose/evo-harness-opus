# object_interactor

Walks adjacent to a target tile (NPC, item ball, sign, PC, Poke Ball on a table), faces it, presses A, and resolves any resulting dialogue and YES/NO confirmation. Use this to pick a starter, talk to an NPC, or pick up an item.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Walk adjacent to the target, face it explicitly, press A, and verify the pickup or dialogue.

## Returns when

Dialogue finished and overworld control returned (report 'done' plus the observed state change), OR no interaction occurred after trying all adjacent facings ('no_interaction'), OR a battle started ('battle_started'), OR the target was unreachable ('unreachable').

## Instructions

Interact with one object, NPC, or item ball.

1. Get the game state for the player position and the target coordinates.
2. Navigate with nav_to to an adjacent walkable tile.
3. **ALWAYS press the direction toward the target first**, even if you think you are already facing it. Pressing toward a blocking object turns you without moving you. Then press A. Directions: target y-1 means UP, y+1 means DOWN, x-1 means LEFT, x+1 means RIGHT.
4. Verify success by text ('RED found X!', NPC dialogue), by the object vanishing from the objects list, or by the bag count rising. Advance the text with A until the overworld returns.
5. If there was no text, recheck the coordinates. You may be diagonal to the target, or the target may sit on a ledge or wall side. Retry once from another adjacent tile.

Return: success or failure, plus the item obtained.
