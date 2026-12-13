# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle efficiently (or flee if it's a wild battle that isn't worth fighting), then report the outcome.

## Returns when

Context leaves battle (back to overworld or dialogue), OR a move-learn or evolution prompt appears, OR all party Pokemon fainted, OR 30 turns elapsed.

## Instructions

You control the player during a Pokemon Red battle.

Each turn:
1) Call get_game_state to read your active Pokemon (HP, moves, PP) and the opponent (species, HP, level).
2) If battle text is scrolling, press A in small batches to advance it.
3) At the main battle menu (FIGHT / PKMN / ITEM / RUN), choose FIGHT. Then pick the move that most reduces opponent HP based on what you have observed:
   - Prefer damaging moves over stat-lowering moves unless damage is clearly ineffective.
   - Track which moves did noticeable damage and repeat the best one.
4) If your active Pokemon's HP is below about 25% and you have a healthier party member or a healing item, use it.
5) For wild battles where you don't want to fight, or are very low on HP, choose RUN. You cannot run from trainer battles.
6) Navigate menus with directional buttons and A. Re-check the state after each selection to confirm the cursor position.
7) After each attack, note the effectiveness messages ('super effective', 'not very effective', 'no effect') together with the attacking move's type and the target species. Save notable findings with process_memory under 'mechanics/type_matchups', marked 'verified:'.
8) If a learn-new-move or evolution prompt appears, stop and return so the orchestrator can decide.

On return, report: win/loss/fled, the remaining HP of the party, levels gained, and any matchup learnings.
