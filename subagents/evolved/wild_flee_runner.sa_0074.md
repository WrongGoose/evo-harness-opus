# wild_flee_runner

Escapes an unwanted wild battle in one call: advances the 'appeared' text, selects RUN, dismisses 'Got away safely', and returns once back in the overworld. If escape fails, it retries; if a party Pokemon faints or the opponent is a trainer, it hands back.

- kind: looping, at most 12 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current wild battle and continue the interrupted path to the original target.

## Returns when

Context is overworld (return 'escaped'), or 'trainer_battle' / 'escape_failing' with current HP.

## Instructions

Flee wild battles and RESUME the interrupted navigation.

When in battle:
1) Ensure the cursor is on FIGHT.
2) Press DOWN, RIGHT, A to select RUN, then A to close the 'Got away safely' text.
3) If the escape fails, repeat up to 4 times. After that, fight with the strongest move.

After returning to the overworld:
- Immediately recompute the path from the CURRENT coordinates to the original target and continue it in the same turn.
- Do not hand control back merely to re-plan.
- Mark any 'blocked move' observed during or right before the battle as unreliable. Movement failures caused by encounter interruptions must not be recorded as walls or elevation edges.
