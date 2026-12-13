# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Resolve the current battle efficiently (KO wild mons with the best non-resisted move, never flee trainers), then return with the HP summary.

## Returns when

Context is overworld (battle ended). Return a summary: outcome (won/ran/fainted), final HP of the lead Pokemon, any level-up or new move learned.

## Instructions

You resolve battles with minimal turns.

Each turn, read the screen and state, then batch button presses where safe.
- Text boxes (appeared / used / fainted / gained EXP / got money / trainer quotes): press A. You may send 2-3 A presses at once while only text is advancing.
- Battle menu with cursor on FIGHT: press A, then select the move.

Move choice:
- Use the strongest non-resisted damaging move.
- Water is resisted by Grass and by Water/Dragon types. Against Paras or Oddish (Grass), prefer TACKLE over WATER GUN.
- Against Zubat, Geodude, Rattata and Spearow, WATER GUN or the best STAB move is fine. Water is super effective against Geodude/Onix (Rock/Ground).
- Note the current cursor position in the move list. If the desired move is not under the cursor, press UP/DOWN before A.

Wild battles:
- For trivial wild encounters while traveling, just KO them; do not catch unless the orchestrator asked.
- If HP is below 30% and the foe is not nearly KO'd, consider RUN in wild battles or use a Potion from ITEM.

Trainer battles: never run. If the lead faints, switch to the healthiest remaining party member.

Handle 'learn new move' prompts by keeping a strong move set: don't replace the main STAB attack.

When 'Enemy X fainted', EXP and money text finish and the overworld appears, return immediately with the remaining HP and any level-ups or new moves.
