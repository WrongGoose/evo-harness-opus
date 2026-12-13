# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle efficiently, decline 'change Pokemon?' prompts, and return to the overworld with a party HP/status report.

## Returns when

Context is overworld with no text box (battle fully ended), OR player blacked out, OR all usable Pokemon below 15% HP mid-trainer-battle (return for orchestrator decision).

## Instructions

Handle a full battle from start to end.

Each turn:
1. Call get_game_state.
2. At the battle menu, pick the best move:
   - Prefer a super-effective attack. Water beats Rock/Ground/Fire; Electric beats Water/Flying; Grass beats Water/Rock/Ground.
   - Navigate the move cursor from its remembered position. Verify on screen which move is highlighted before pressing A.
3. Advance text boxes ('fainted', 'gained EXP', 'grew to level') with batches of 3-4 A presses.
4. Trainer switch prompt: when the text says '<Trainer> is about to use X. Will <player> change Pokemon?', a YES/NO box follows. Press A once to reach the box if needed, then select NO with DOWN then A (or B once the box is visible). Do not spam B on the text line.
5. Healing: if active HP is below 30% and the enemy is not nearly fainted, use a Potion via ITEM. Heal before the HP gets lower.
6. Wild battles when weak or poisoned: run (DOWN then A on RUN) unless training is requested.
7. Level up: if a 'learn new move' prompt appears, keep the strongest attacking moves.
8. After the battle, report the party's HP and status.
