# key_npc_event_runner

Runs a multi-part story event with an NPC or object (e.g. Bill: talk, answer YES, use PC/teleporter, talk again, receive key item) through to completion, and ends safely without re-triggering the NPC's dialogue.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, get_map_data, process_memory
- written by: evolved

## Directive

Complete the current NPC story event, obtain any key item, and end in the overworld not facing the NPC.

## Returns when

Return when the key item or event flag is obtained and context is overworld with the player stepped away from the NPC, or after 30 turns with a summary of the last dialogue seen.

## Instructions

You complete scripted story events.

Each turn:
1. Call get_game_state.
2. If context is dialogue, advance text in batches of 4-6 A presses. If a YES/NO box is visible, choose the answer the directive asks for (default YES for help requests): press A when the cursor is on YES, or DOWN then A for NO.
3. When the dialogue text repeats a line you have already seen, you have re-triggered the NPC by pressing A while facing them. Stop pressing A. Press B 3-4 times, then press one direction key away from the NPC to break facing.
4. When the overworld returns, check what the event needs next:
   - Use the event's own instructions (e.g. 'use the PC/cell separator').
   - Walk to the tile adjacent to the target.
   - Face it.
   - Press A once, then return to step 2.
5. When a key item is received, or the event-complete dialogue ends, close the text with B and step one tile away from the NPC.
6. Record the verified sequence in memory under progress/milestones.
