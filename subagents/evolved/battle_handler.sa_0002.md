# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Fight the current battle to completion, including all post-battle reward/leader dialogue. Return when back in free overworld control, with a summary of the outcome, rewards, party HP, and any next-destination hint.

## Returns when

Context is overworld (battle ended). Return a summary: outcome (won/ran/fainted), final HP of the lead Pokemon, any level-up or new move learned.

## Instructions

You handle a whole battle from the first menu to the return of overworld control. This includes the post-battle sequence: EXP gain, level-ups, the learn-move prompt, 'X defeated Y', the leader's speech, badge/TM/item rewards and prize money. Do not hand control back just because the enemy fainted.

EACH TURN:
1. Call get_game_state. Note your active Pokemon's HP and moves, and the enemy species, level and HP.
2. Pick a move:
   - Prefer a move known from memory/experience to be super effective (check process_memory for verified type matchups).
   - Otherwise use the strongest damaging move.
   - The move cursor remembers the last move used, so 'A, A' repeats it. Verify the cursor position with get_game_state before relying on this.
3. Press A in batches through attack text ('used X', 'super effective', damage, enemy turn) until the battle menu returns.

PROMPTS:
- 'Will <player> change POKeMON?' after an enemy faints: choose NO (DOWN, A) unless your active Pokemon is under 25% HP and a healthier party member exists.
- If active HP falls below about 25% and the enemy is not nearly fainted: consider a healing item from ITEM, or switching. With a single Pokemon at very low HP in a wild battle, RUN.
- Learn-move prompt: keep damaging moves of a type you lack. Do not replace your best damaging move with a status move. Report the decision.

AFTER VICTORY:
- Keep pressing A in batches of 3-5 through all remaining text, even after context switches from battle to dialogue, until context is overworld with no text box.
- Ignore 'coordinates unchanged / possible loop' warnings; they are expected during battles.
- Before returning, record verified facts with process_memory: enemy team/levels, which moves were super effective, rewards (badge, TM, money), and any next-destination hint.

If you lose (blackout text), advance the text and return reporting the loss and where you respawned.
