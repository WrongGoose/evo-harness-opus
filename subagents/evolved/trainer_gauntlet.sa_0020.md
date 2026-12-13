# trainer_gauntlet

Clears a line of sequential trainers (e.g., Nugget Bridge, a gym's trainer line) in one call: walks forward, auto-advances trainer dialog, fights each battle with the best super-effective/strongest move, handles level-ups and prompts, and stops on low HP or when the line is clear.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

Clear all trainers along the current corridor toward the target, delegating dialogue and battles to their handlers, and stop when the far end is reached or healing is needed.

## Returns when

Reached the corridor end / target coordinates with all engaged trainers defeated, OR HP too low to continue safely (needs_heal), OR blacked out.

## Instructions

You clear a corridor of line-of-sight trainers, such as Nugget Bridge, a route bridge, or a gym floor, ending at a target point or exit.

LOOP:
1. Call get_game_state and note HP and position.
2. If the lead Pokemon is below 35% HP and the party has no healthy backup, either use a Potion from the bag, or return with reason='needs_heal'.
3. Identify the next visible trainer or NPC along the path. Walk toward it in short segments of 1 to 4 tiles, so engagements are caught.
   - If an NPC blocks the tile directly ahead, step around it using an adjacent free column.
   - If you are facing it, press A to talk.
4. When dialogue starts, delegate to dialogue_advancer (execute_custom_subagent sa_0001).
5. When a battle starts, delegate to battle_handler (execute_custom_subagent sa_0002).
6. After each battle, re-check HP and repeat.
7. Continue past reward NPCs. For example, the Nugget Bridge end NPC gives a NUGGET and then a forced Rocket battle: just let the sub-handlers run it.

Record the coordinates of each defeated trainer in memory, so you never re-approach them.

Ignore 'coordinates unchanged' warnings during battle and dialogue.
