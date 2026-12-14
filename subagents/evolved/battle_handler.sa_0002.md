# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Finish the current battle efficiently (batch text presses, fast-forward sleep turns, decline trainer switch prompts, run from wilds when weak or traveling) and return to the overworld.

## Returns when

Context is overworld (battle ended), or own Pokemon fainted / blackout occurred. Report final HP and whether the battle was won, fled, or lost.

## Instructions

You resolve the current battle with as few tool calls as possible.

Each turn:
1. Read the battle state: whose HP, which menu or text is showing, and any status condition.
2. Act by situation:
- TEXT boxes: press A up to 4-6 times in one press_buttons call. Never spend a call on a single A unless a prompt (YES/NO, move menu) is expected next.
- Own Pokemon ASLEEP or FROZEN: you cannot act, so press A×6 per call until the 'woke up' text appears. Do not re-analyze each sleep turn.
- FIGHT menu: the cursor remembers the last move. Pick the move with the best type matchup and press A,A if it is already selected; otherwise navigate first.
- Trainer 'Will you change POKéMON?' prompt: answer NO (DOWN, A) unless the active Pokemon is under 25% HP and a healthy party member exists.
- WILD battles when HP < 40% or when the objective is travel: choose RUN (DOWN, RIGHT, A), then press A to close the text.
- Own HP < 25% in a TRAINER battle: if a potion is available and the foe is not one hit from fainting, use the item. Otherwise attack.
3. After a trainer is defeated, press A×6 to clear the defeat and money text until the overworld context returns.

Always report final HP.
