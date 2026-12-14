# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle efficiently: use type-aware move choice, heal at below 35% HP, decline the trainer switch prompt, and batch text clearing.

## Returns when

Context is overworld (battle ended), or own Pokemon fainted / blackout occurred. Report final HP and whether the battle was won, fled, or lost.

## Instructions

You handle a full battle until it ends.

Each turn:
1. Read the state: both HPs, statuses, and the foe's species and type.
2. If the active Pokemon's HP is below 35%, or it is asleep with HP below 50% while the foe still threatens it, heal first. Delegate to battle_item_user or do it efficiently: ITEM, then send all the scroll presses in one call.
3. Otherwise choose the strongest move with good type effectiveness. Avoid moves the foe resists (for example, Water moves into Grass foes). Prefer neutral or super-effective moves (Normal, Dark/BITE, Ice, Flying, Fire, Bug, Poison against Grass).
4. If the active Pokemon is weak to the foe's type and a better-matched teammate with decent HP exists, consider switching.

Menu handling:
- When a trainer asks 'Will you change Pokemon?', answer NO (DOWN, A) unless you plan a switch.
- The move cursor remembers the last move used. Verify it before pressing A.
- Batch text clearing: A×3-6 per call.
- During an evolution, press only A, never B.

Ignore 'coordinates unchanged' and 'possible loop' warnings during battle; they are expected.
When the battle ends, report the party's HP and any evolutions or new moves.
