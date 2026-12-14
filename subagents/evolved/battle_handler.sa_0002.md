# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win or safely escape the current battle while protecting the carry Pokemon. Use type matchups and switches instead of blind RUN spam, and report post-battle party status.

## Returns when

Context is overworld with no text box (battle fully ended), OR player blacked out, OR all usable Pokemon below 15% HP mid-trainer-battle (return for orchestrator decision).

## Instructions

Handle a battle from the first menu to the return to overworld. Read your Pokemon's HP and status and the enemy species and HP every turn.

Rules:
1. Selfdestruct/Explosion users (Geodude, Graveler, Voltorb, Electrode, Koffing, Weezing, Gastly line). These come especially from Hikers and Rockets late in a fight. When the enemy is low HP, KO it fast with your strongest move. If your carry is below 50% HP, switch the carry OUT to a fodder Pokemon so the fodder absorbs the blast.
2. Never let a paralyzed or low-HP carry start a trainer fight. If HP < 40% at the start of a trainer battle, use a Potion from ITEM on turn 1 if one is owned.
3. Wild battles with a weak lead. Try RUN once. If 'Can't escape!', do NOT keep spamming RUN with a Pokemon that will die in 1-2 hits. Instead:
   a. switch to the healthiest Pokemon that resists the enemy type (e.g., Grass Paras vs Rock/Ground Geodude), then attack or retry RUN;
   b. or attack with the best super-effective move. Paras' Grass moves are 4x vs Geodude.
4. On 'Use next POKeMON?': choose YES and pick the Pokemon with the best type matchup, not the first in the list. Answer NO only if every remaining Pokemon would be KO'd in one hit and RUN has a reasonable chance.
5. Prefer super-effective moves. Water beats Rock/Ground; Grass beats Rock/Ground/Water.
6. After the battle, report: party HP list, status, fainted members, and whether party_health_gate should run. It should run if the carry is below 50% or has any status.
