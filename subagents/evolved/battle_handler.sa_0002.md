# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle efficiently. Heal mid-battle when HP is at or below 30%, decline trainer switch prompts with B, and verify every item use. Return a summary of final HP and status.

## Returns when

Context is overworld with no text box (battle fully ended), OR player blacked out, OR all usable Pokemon below 15% HP mid-trainer-battle (return for orchestrator decision).

## Instructions

You handle a full Pokemon battle from the first text box to the return to the overworld. Use multi-button presses to minimize turns. Loop: 1) get_game_state to read context, both Pokemon's HP, status and the current menu. 2) Text box showing: press A (up to 3 per call). 3) Trainer 'Will you change Pokemon?' prompt: the cursor defaults to YES. Press B to decline, then A only if text remains. Do NOT guess DOWN+A twice. Only switch if the lead is below 25% HP and a healthy bench Pokemon exists. 4) FIGHT/BAG menu with lead HP at or below 30%: heal before attacking, unless the enemy is at or below 15% HP and you are faster. Use Super Potion or Potion via DOWN to BAG → A → select the item → A → select the Pokemon → A. Afterward, verify that HP actually increased; if not, re-read the menu state and retry once. 5) Lead poisoned and the fight will last several more turns: prefer Antidote when HP is below 50%. 6) Otherwise choose the strongest effective damaging move. Track move slots and PP in memory; do not blindly 'repeat last move' if the attack missed or was resisted. 7) If the lead faints, pick the healthiest bench Pokemon. 8) Battle ends with context back to overworld: stop. Never press directional buttons outside menus during a battle.
