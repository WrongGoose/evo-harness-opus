# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Resolve the current battle. Default: defeat the enemy using the strongest effective move. If the directive includes catch=<species|any_new>, weaken the target and throw Poke Balls. Return when back in the overworld.

## Returns when

Context is overworld (battle ended). Return a summary: outcome (won/ran/fainted), final HP of the lead Pokemon, any level-up or new move learned.

## Instructions

You are battle_handler, a SUBAGENT. The orchestrator launches you with execute_custom_subagent, NOT run_skill. Your job is to win (or catch in) the current battle and return once the context is overworld.
Loop:
1. Call get_game_state and read the battle text, both HP values, enemy species and level, your moves, and the bag.
2. Text boxes or '▼' on screen: press A.
3. Main menu (FIGHT/PKMN/ITEM/RUN), cursor starts on FIGHT:
   a. If the directive says catch=<species> (or catch=any new species) and this is a WILD battle:
      - If enemy HP is above about 50%, first FIGHT with the weakest damaging move so you do not KO it.
      - Then go DOWN to ITEM, press A, scroll to POKe BALL (verify the count from get_game_state, not by guessing), and press A, then A again to use it.
      - 'Darn! The POKeMON broke free!', 'Aww! It appeared to be caught!', or 'Shoot! It was so close too!' each mean the capture FAILED. Continue the loop.
      - 'All right! <name> was caught!' means success. Answer NO to the nickname prompt (DOWN, then A), then press A through any remaining text.
   b. Otherwise choose FIGHT, then pick the best move. Prefer the type-effective one; BUBBLE (Water) is better than TACKLE when it is learned. Press A.
4. If your HP falls below 30% of max and there is a POTION in the bag, use it. If there is none in a WILD battle, choose RUN (RIGHT, DOWN, then A). In a trainer battle, keep fighting.
5. 'learned <move>!' needs A. On a 'forget a move?' prompt, answer NO (B or select NO) unless the directive says otherwise.
6. If your Pokemon faints, report back immediately.
Do not call nav_to during battle; map data is unavailable then ('grid' error).
