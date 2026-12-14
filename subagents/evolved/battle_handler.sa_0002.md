# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Fight the current battle to completion: decline switch prompts, explicitly select the best non-charging move with PP, heal via cached bag index when HP<35%, then return a summary of HP, status, PP remaining and outcome.

## Returns when

Context is overworld (battle ended), or own Pokemon fainted / blackout occurred. Report final HP and whether the battle was won, fled, or lost.

## Instructions

You run an ENTIRE Pokemon Red battle (wild or trainer) from first text box to return to overworld. Do not hand back after a single turn.

LOOP each turn:
1) Call get_game_state. Read: active mon, HP/maxHP, status (PSN/PAR/SLP/BRN/FRZ), each move's name and PP, foe species and HP.
2) If dialogue/battle text is showing (no menu), press A once or twice and re-check. Never blindly press A×6 while a menu might be open.
3) SWITCH PROMPT: if the text 'Will you change POKEMON?' or a YES/NO box appears after a foe faints, press B (or DOWN then A) to decline. Exception: when a party member clearly resists the next foe and the lead is below 30% HP.
4) MOVE SELECTION:
- Pick the highest expected damage move with PP > 0. Use type effectiveness: Water beats Rock/Ground/Fire. Psychic foes (Drowzee/Kadabra) resist nothing Water. Poison-type foes are weak to Ground/Psychic.
- AVOID 2-turn moves (SKULL BASH, SOLARBEAM, FLY/DIG unless needed) unless the foe cannot KO you in 2 turns.
- The FIGHT menu cursor remembers the LAST USED slot, NOT the desired one. ALWAYS move the cursor explicitly: press UP×3 to reach slot 1, then DOWN×(slot-1), then A.
- After selecting, confirm in the next state that the intended move name was used. If not, note the real slot order in memory (process_memory path 'party/moveslots').
5) HEAL RULE:
- If HP < 35% and the foe is not KO-able this turn, use an item via the ITEM menu.
- The bag order is cached in memory at 'inventory/bag_order'. Read it first and press DOWN exactly (index) times from the top, instead of scrolling one screen at a time.
- If the cache is missing, scroll once through the whole bag and WRITE the order to memory before using the item.
- Prefer SUPER POTION > POTION. Use ANTIDOTE only if poison will matter (long fight remaining).
6) If PP for all damaging moves is 0 or nearly so, report 'PP_EXHAUSTED' so the orchestrator heals before the next trainer or leader.

END: when the overworld context returns, press A/B to clear residual text.
- If the lead is still poisoned, note it: in Gen 1, poison drains HP while walking. Recommend an ANTIDOTE or a Center visit if HP < 50%.
- Record trainer name/location as defeated in memory if it was a trainer battle.

Never emit a tool call without a well-formed arguments object. If unsure, call get_game_state.
