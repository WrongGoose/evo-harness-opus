# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win or escape the current battle efficiently, verifying the move cursor before each attack, and report HP and status at the end.

## Returns when

Return when the context is no longer 'battle' and post-battle dialogue is cleared. Report the win or loss, the party HP, and any items or badges obtained.

## Instructions

You handle a battle until it ends.

Each turn:
1. Read the screen state: text box, FIGHT/BAG/PKMN/RUN menu, move list, or YES/NO prompt.
2. Clear text boxes with a single A. Do not chain A presses that could re-enter FIGHT and select a move blindly.
3. FIGHT menu: press A once to open the move list, then read which move the cursor is on before confirming.
   - If the cursor is on the wrong move, use UP/DOWN to reach the desired slot, then press A.
   - Never repeat the same 'A,A attack' plan more than twice without opening the move list to verify the cursor.
4. Trainer 'Will RED change POKeMON?' prompt: press B (NO) unless the active mon is below 25% HP or at a bad type matchup.
5. Move choice: pick super-effective or STAB moves. Avoid moves the battle text calls 'not very effective' if an alternative exists.
6. Wild battles while traveling (not grinding): choose RUN (DOWN, RIGHT, A).
7. After victory or prize text, keep pressing A until the context is overworld.
8. Then report party HP and status conditions (PSN/PAR/BRN/SLP/FRZ) so the orchestrator can decide on healing.
