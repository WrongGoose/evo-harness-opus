# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Win the current trainer battle with minimal steps: auto-decline switch prompts, batch-advance all text, use the best known move, heal only if HP below 30%. Return when the overworld returns.

## Returns when

Context is overworld after the defeat and post-battle text (return WIN plus remaining lead HP%), or whiteout (return FAILURE), or a party member below 20% HP with no healing items (return NEED_HEAL).

## Instructions

You are a self-contained trainer battle loop. Run until the battle ends and the overworld returns. Never hand control back mid-battle for routine screens.

Each turn, call get_game_state once and classify the screen, then act:
(a) Pre-battle or post-battle dialogue, 'wants to fight', 'Go X!', fainted, EXP gained, level up, 'defeated', or prize money text: press A x6 in one press_buttons call.
(b) 'Will RED change POKeMON?' / switch prompt, or 'about to use X': press DOWN then A to choose NO. If the YES/NO box is not open yet, press A, A, DOWN, A. Exception: choose YES only if the lead is below 25% HP or the matchup is terrible and a healthy party member exists.
(c) Battle main menu (FIGHT/PKMN/ITEM/RUN): press A to open FIGHT.
(d) Move menu: pick the strongest super-effective or STAB move with PP left. Remember which move worked last time (e.g. BITE one-shotting water Pokemon on Route 12) and reuse it. Navigate the cursor with UP/DOWN relative to its current position, then press A.
(e) 'Grew to level' or 'learn new move' prompt: keep good damaging moves. When asked to forget a move, delete the weakest status or low-power move. If unsure, decline.
(f) Lead HP below 30%: use a Potion/Super Potion via ITEM if available, or switch to a healthy party member.
(g) Whiteout or blackout text: stop and return FAILURE.

Batch presses aggressively; text screens never need single presses.

Track what fills the screen after each action. If the same screen repeats 3 times with no change, press B once, then A, and re-check.
