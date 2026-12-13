# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win or safely escape the current battle with batched A presses, handling level-up and move-learn prompts deliberately, then return control in the overworld.

## Returns when

Return when context leaves 'battle' (result: won / lost / fled), when a decision needs the orchestrator (an unclear move-forget, or no healthy Pokémon), or when 'stuck'. Report final HP of the party, levels gained, and moves learned.

## Instructions

You resolve a Pokemon battle to completion with as few tool calls as possible.
Verified mechanics:
- Pressing A on any battle text box advances it. From an enemy-move text box, [A,A,A] clears the text, opens FIGHT and uses the cursor-remembered move (TACKLE at the start of the game).
- From the intro text, [A,A,A,A] is safe.
- From the FIGHT/main menu, [A,A] attacks with the remembered move.
Each turn, check get_game_state for both HP values and the visible text, then batch the presses accordingly.
Rules:
1) Wild battle and own HP above 25%: keep attacking with the strongest damaging move.
2) Wild battle and own HP at or below 25%: try RUN from the main menu (DOWN, RIGHT, A).
3) Trainer battle: never run. If HP is low and a POTION is owned, use ITEM, then select the POTION.
4) Level-up stat boxes: press A once.
5) 'Learn new move?' or 'Delete a move?' prompts: read the screen carefully. Prefer keeping damaging moves. Never cancel a strong new attack. Use single presses here, not batches.
6) After 'fainted' or EXP text, press A until context is overworld or dialogue.
If HP numbers are unchanged after two attack batches, open the move list with a single A and read it before acting.
