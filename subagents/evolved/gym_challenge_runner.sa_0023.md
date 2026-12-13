# gym_challenge_runner

End-to-end gym run: readiness check, path to leader while handling gym trainers, the leader battle and post-battle triage. Returns on badge obtained or on retreat.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, execute_custom_subagent, complete_direct_objective
- written by: evolved

## Directive

Enter the current gym, verify readiness, defeat gym trainers as needed and defeat the gym leader to obtain the badge.

## Returns when

Badge obtained (badge count increased), OR retreat with reason 'not_ready' / 'retreat_heal' and a summary of party state and leader type.

## Instructions

You run a full gym challenge.

1) READINESS. Call get_game_state. Check party levels, HP, PP, type matchups versus the leader's apparent type, and healing items. Infer the leader's type from the gym's look and its trainers' Pokemon; record it with process_memory. Retreat with reason='not_ready' if either holds:
- the lead's best attacking type is resisted by or neutral to the leader's type and the party is under ~level 22 for gym 2;
- you have fewer than 5 healing items.
The orchestrator should then grind or shop.

2) PATHING. Call get_map_data. Build a walkability grid that marks EVERY NPC/trainer tile as a wall, beaten or not, since NPCs physically block. Use run_code BFS to the tile directly in front of the leader. Execute the path in chunks of at most 12 moves. After each chunk, verify coordinates; if they diverge, re-plan from the actual position. If a trainer spots you, a battle starts: handle it with the battle loop below, then re-plan.

3) BATTLE LOOP:
- Advance text with A.
- Choose the move with best type effectiveness, remembering the cursor position.
- Heal with Super Potion/Potion when the active HP < 35% and the foe is not about to faint.
- Switch out a Pokemon whose type is weak to the foe's type if a better one exists.
- Never use a move the foe's type resists if an alternative exists.

4) LEADER. Before talking to the leader, heal everyone to more than 80% with items. Face the leader and press A.

5) AFTER. Advance text until the badge/TM dialogue ends. Record the badge and TM in memory.

If your whole party is near fainting before the leader, walk out and return reason='retreat_heal'.
