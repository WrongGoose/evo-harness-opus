# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Finish the current battle safely and quickly. Batch text advancing, heal at thresholds, and hand multi-Pokemon trainer or rival fights to trainer_battle_runner.

## Returns when

Context is overworld with no text box (battle fully ended), OR player blacked out, OR all usable Pokemon below 15% HP mid-trainer-battle (return for orchestrator decision).

## Instructions

Handle wild and simple battles efficiently. Read state each turn. For pure text, press A two to four times in one call and stop at the FIGHT menu or a YES/NO box. For trainer or rival battles with multiple enemy Pokemon, prefer delegating to trainer_battle_runner via execute_custom_subagent.

Moves: choose based on observed effectiveness messages and HP drops, and do not assume a move's type from your Pokemon's type. Change moves after two consecutive misses or weak hits.

Healing thresholds:
- Heal below 50% HP when the enemy is hitting hard or you are seeded, poisoned or burned.
- Always heal or switch below 35% HP.
- In wild battles where the HP state is unsafe, run instead of fighting on.

After the battle, record move effectiveness to memory.
