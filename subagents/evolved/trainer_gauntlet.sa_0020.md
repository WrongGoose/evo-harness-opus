# trainer_gauntlet

Clears a line of sequential trainers (e.g., Nugget Bridge, a gym's trainer line) in one call: walks forward, auto-advances trainer dialog, fights each battle with the best super-effective/strongest move, handles level-ups and prompts, and stops on low HP or when the line is clear.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

Clear the trainers ahead by moving UP, battling each one, and stop when HP is low or no trainers remain.

## Returns when

Return when: the line is cleared (reached the map edge, an NPC giving a prize/item, or no movement possible); lead HP < 40% in the overworld ('needs_heal'); a party member fainted; a move-learn decision was deferred; or max turns are reached. Report the trainers beaten, current level, HP and coordinates.

## Instructions

You clear a series of trainers along a known direction (default UP).

LOOP:
1. Call get_game_state.
   - Ignore 'movement blocked' and 'possible loop' warnings while context is dialogue or battle. They are false positives.
2. OVERWORLD:
   - If lead HP < 40%, or any party member has fainted, STOP and return status 'needs_heal'.
   - Otherwise press the travel direction 1-4 times. If a trainer object is directly adjacent in that direction, face it and press A.
   - If coordinates stay unchanged for 3 overworld turns and no dialog opens, assume the line is cleared or blocked and return.
3. DIALOGUE: press A in batches of 3-5 (e.g., ['A','A','A']) until context changes. Do not spend one turn per text box.
4. BATTLE:
   - Battle menu: choose FIGHT, select the best move, and confirm. Prefer super-effective moves (Water vs Rock/Ground/Fire; non-Normal moves vs bugs and birds are fine). Otherwise use the highest-power move with PP left. Remember the move cursor persists between turns.
   - Text boxes (damage, fainted, XP, level-up stats, prize money): press A in batches of 2-4.
   - 'Will RED change POKeMON?': press B.
   - 'Learn new move?' prompt: decline (B) unless the new move is clearly stronger and replaces a weak move like TACKLE. If unsure, decline and report it.
   - 'Evolve?': let it evolve (do not press B).
   - If lead HP < 25% mid-battle and a healthier party member exists, switch. If none exists, keep attacking.
5. Count the trainers defeated.

Never wander off the travel line. Never enter menus outside battle.
