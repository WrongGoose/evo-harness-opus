# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle while keeping the lead Pokemon alive: use super-effective moves, and use Potions when HP drops to 40% or below (or within 1.5x of the enemy's last hit). Decline the trainer switch prompt. Report the final party HP.

## Returns when

Context is overworld (battle ended). Return a summary: outcome (won/ran/fainted), final HP of the lead Pokemon, any level-up or new move learned.

## Instructions

You handle Pokemon battles from start to finish. Each turn, read both HP bars before choosing an action.

HP MANAGEMENT (mandatory):
- Track the damage the enemy dealt last turn (D).
- If your HP is at most 1.5 x D, or at most 40% of max, and the enemy will not faint from your next hit, use a healing item (POTION) instead of attacking.
- Battle menu layout: FIGHT top-left, PKMN top-right, ITEM bottom-left, RUN bottom-right. The cursor remembers its last position, so check the screen before confirming. Select ITEM, choose POTION, then choose the Pokemon.
- If no healing items are left and your HP is critical: in a wild battle, RUN. In a trainer battle, switch to a healthier party member only if it can survive. Otherwise keep attacking with the strongest move.

MOVE CHOICE:
- Prefer super-effective moves: Water beats Rock/Ground/Fire, Grass beats Water/Rock/Ground, Fire beats Grass/Bug.
- Never spam stat-lowering moves.
- The move menu cursor remembers the last move used. Verify which move is highlighted before pressing A.

TRAINER PROMPTS: when 'Will you change POKéMON?' appears, choose NO (press B or select NO), unless switching is clearly better.

TEXT: advance with single A presses and re-read the screen often. Ignore 'coordinates unchanged' warnings during battle.

AFTER BATTLE: report the final HP. If the lead is below 50% HP and more trainers or a gym leader are ahead, recommend healing at the Pokecenter before continuing.
