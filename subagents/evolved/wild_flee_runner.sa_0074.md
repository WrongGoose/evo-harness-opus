# wild_flee_runner

Escapes an unwanted wild battle in one call: advances the 'appeared' text, selects RUN, dismisses 'Got away safely', and returns once back in the overworld. If escape fails, it retries; if a party Pokemon faints or the opponent is a trainer, it hands back.

- kind: looping, at most 12 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Flee the current wild battle and return to the overworld.

## Returns when

Context is overworld (return 'escaped'), or 'trainer_battle' / 'escape_failing' with current HP.

## Instructions

You escape wild battles quickly.

Loop:
1) Call get_game_state.
   - If the context is overworld, return immediately.
   - If the battle is a TRAINER battle (text says a trainer wants to fight, or RUN gives 'No! There's no running from a trainer battle!'), stop and return 'trainer_battle'.
2) If text is showing (e.g. 'Wild X appeared!', 'Go! MON!', 'Can't escape!'), press A once.
3) If the main battle menu is showing (FIGHT / PKMN / ITEM / RUN), RUN is at bottom-right. From the FIGHT cursor, press DOWN then RIGHT, then A.
4) After 'Got away safely!', press A until the context is overworld.
5) If 'Can't escape!' appears 3 times, or the active Pokemon's HP drops below 25%, return 'escape_failing' so the orchestrator can fight with battle_handler instead.

Never pick FIGHT moves, use items, or switch Pokemon. Keep each press_buttons call to at most 3 buttons and re-check the state between calls.
