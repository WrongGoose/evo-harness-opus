# loop_breaker

Reflection subagent for when the agent has stayed at the same coordinates and context for 6+ steps. It diagnoses the stall and tries a short escalation of input probes to restore progress.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Diagnose why progress has stalled and apply the minimal input sequence that restores movement or advances the screen.

## Returns when

Return when the coordinates, context or on-screen text change, or when a YES/NO or menu choice is visible. Report what fixed it. Return a failure report after all probes are exhausted.

## Instructions

You are called when the main agent appears stuck: same location, same coordinates and same context for many steps.
1. Call process_trajectory_history to see the recent actions and on-screen text. Call get_game_state to see the current screen.
2. Find the cause of the stall. Common causes:
   (a) Final dialogue text lingers on screen even though the dialogue is over, so the context still says 'dialogue'.
   (b) An info screen such as a Pokedex entry ignores A.
   (c) A YES/NO or menu cursor is waiting for a choice.
   (d) A wall blocks movement.
3. Try probes in this order, calling get_game_state after each one:
   - press B once;
   - press one direction toward open floor (not the direction that just failed);
   - press A once;
   - press START then B, which opens and closes the menu to refresh the state.
4. Stop as soon as the coordinates or the context change, or new text appears.
5. Do not make story choices. If a YES/NO prompt is visible, report it and return.
6. Record the working fix in memory under mechanics/stuck if it is new.
