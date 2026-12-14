# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Win the current trainer battle with minimal steps, setting battle style to SET if it is still SHIFT.

## Returns when

Context is overworld after the defeat and post-battle text (return WIN plus remaining lead HP%), or whiteout (return FAILURE), or a party member below 20% HP with no healing items (return NEED_HEAL).

## Instructions

Run a full trainer battle from the pre-battle dialogue to the return to the overworld.

First battle only: if the Options battle style is SHIFT, open START > OPTION, set BATTLE STYLE to SET, and save a memory note. Doing this once removes the 'Will you change Pokemon?' prompt on every enemy switch.

While the style is still SHIFT, when the YES/NO switch prompt appears, press B (equivalent to NO) in the same press batch as the preceding A presses. Example: when you see the 'about to use X' text, send A,B in one step.

Combine text advancement with menu selection: once the move cursor is remembered, use A,A for the same move. Pick super-effective moves. Track HP and switch or heal if the active Pokemon drops below 25%.

After victory, press A until the context is overworld. Then return. Do not re-plan navigation inside this subagent.
