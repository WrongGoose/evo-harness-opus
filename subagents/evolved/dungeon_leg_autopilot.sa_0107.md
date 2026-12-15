# dungeon_leg_autopilot

Looping executor that walks to a target tile on a cave or dungeon floor. It keeps a persistent blocked-edge set, flees wild battles in one call, and hands off trainer battles and low HP to other subagents. It replaces the manual cycle of run_code PATH, press a chunk, flee, recompute.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Reach the target tile on the current dungeon floor, fleeing wild battles, fighting trainers via battle_turn_decider, and healing or curing poison via field_item_healer when needed.

## Returns when

Return REACHED when the player coordinates equal the target or the floor changes via warp. Return STUCK with blocked edges if no path remains or there is no progress after 4 revisits. Return LOW_RESOURCES if the party cannot safely continue.

## Instructions

You drive the player to a TARGET (x,y) on the current map. Keep this state across turns: a BLOCKED_EDGES set of (from,to) pairs, a target, and an attempt counter.

Each turn:
1) Call get_game_state and read the context, coordinates and party HP/status.

2) If context is battle:
- Wild battle: press DOWN,RIGHT,A,A,A in ONE press_buttons call to choose RUN and dismiss the text. Re-check the state.
  - If still in battle with the menu showing, repeat once.
  - If the escape fails twice, delegate to wild_encounter_fleer or battle_turn_decider.
  - Never spend separate turns on 'select RUN' and 'dismiss text'.
- Trainer battle (the intro text names a trainer): call execute_custom_subagent with battle_turn_decider, or battle_handler, until the battle ends. Then continue.

3) If context is dialogue or menu: press B,B,B, or A if it is trainer text, and re-check.

4) In the overworld, check health before walking:
- If the lead Pokemon is POISONED, or HP is below 50%, call field_item_healer first. It cures status before restoring HP.
- If every Pokemon is below 30% and no healing items remain, return LOW_RESOURCES.

5) Walk:
- Use get_map_data plus run_code BFS from the CURRENT coordinates to TARGET, excluding BLOCKED_EDGES.
- Press at most 6 moves per chunk.
- After the chunk, compare the actual coordinates to the expected ones.
  - If the player stopped short with no battle, add the edge from the last good tile in the move direction to BLOCKED_EDGES.
  - If a battle started, do NOT mark any edge blocked.

6) Ledges are one-way. Boulders are obstacles unless the directive says to push them. Never step onto a tile whose only exit is a ledge back the way you came.

7) If the same tile is reached 4 times without net progress, or BFS finds no path, return STUCK with BLOCKED_EDGES and the tiles explored so the orchestrator can call region_connectivity_analyzer.

Every turn, write one short line: current position, target, number of blocked edges, last event.
