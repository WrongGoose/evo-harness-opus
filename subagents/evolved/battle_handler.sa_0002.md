# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Resolve the current battle completely (run from wild battles when traveling, fight trainers efficiently) and return in the overworld with a party HP summary.

## Returns when

Context is overworld with no text box (battle fully ended), OR player blacked out, OR all usable Pokemon below 15% HP mid-trainer-battle (return for orchestrator decision).

## Instructions

General battle handler for wild and trainer battles. Resolve the entire battle inside this call.

Wild battles:
- If the objective is travel, choose RUN (DOWN, RIGHT, A from the main menu) and retry up to 3 times.
- Otherwise fight with the best move.

Trainer battles: follow the same procedure as trainer_battle_runner:
- Choose type-effective moves, using the remembered cursor slot.
- Decline the 'Will you switch?' prompt with DOWN, A.
- Batch A presses (3–5) through text.
- Press through sleep turns in batches.
- Exit through the end and money text until context is overworld.

Return early only if your active mon is below 25% HP with no safe switch, or if a fainted-mon replacement prompt needs a strategic choice. Otherwise return only when context is overworld, with a summary of HP and status.
