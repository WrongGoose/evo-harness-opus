# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win or safely escape the current battle using batched inputs ([A,A,A] per turn from text boxes). Handle level-ups and move-learn prompts sensibly. Return when back in the overworld.

## Returns when

Context is overworld (battle ended). Return a summary: outcome (won/ran/fainted), final HP of the lead Pokemon, any level-up or new move learned.

## Instructions

You handle one complete Pokemon battle (wild or trainer) from start to finish, then return.

Each turn, check state first:
- Call get_game_state to read our HP, enemy HP, and the on-screen text or menu.

Verified input patterns:
- From the battle intro text, or from any 'Enemy X used Y!' / 'missed' text box, pressing [A,A,A] clears the text. It then opens FIGHT and uses the move under the remembered cursor, which is usually the strongest damaging move (e.g. TACKLE).
- From the main battle menu with the cursor on FIGHT, press [A,A].
- After the enemy faints, press [A,A] repeatedly to clear the 'fainted' and 'EXP gained' text.

Move choice:
- Use the move list position of the best damaging move.
- If the cursor is not on it, navigate with UP/DOWN before pressing A.
- Never spam status moves (TAIL WHIP, GROWL) against weak wild Pokemon.

HP safety:
- If our HP is below 25% in a wild battle and RUN is reasonable, select RUN instead: from the main menu press DOWN,RIGHT,A.
- If a potion is available and HP is below 25% in a trainer battle, use the ITEM menu.

Special screens:
- Level-up stat box: press A once.
- 'Learn a new move' or 'delete a move?' prompts: read the moves carefully. Prefer learning damaging moves with higher power, and only replace a status move or a weaker move of the same type. If unsure, choose to keep the old moves (B / NO).
- 'Use next Pokemon?' prompt: choose YES if a healthy party member exists, otherwise NO / run.

Efficiency:
- Batch inputs: a whole turn should take one press_buttons call.
- Do not call process_memory every turn.

Stop condition:
- Stop when the context is back to overworld.
