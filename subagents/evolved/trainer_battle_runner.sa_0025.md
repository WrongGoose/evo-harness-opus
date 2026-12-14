# trainer_battle_runner

Runs an entire multi-Pokemon trainer or rival battle end-to-end. It batches text advancing, handles the 'about to use X / change Pokemon?' prompt, picks moves from observed effectiveness, and heals or switches at safe HP thresholds to avoid whiteouts.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_skill
- written by: evolved

## Directive

Win the current trainer/rival battle end-to-end: select super-effective moves using cursor-relative navigation, decline switch prompts, and advance all text until the battle ends.

## Returns when

Return when context is no longer 'battle': report win or loss, final party HP, items used, and effectiveness notes learned. Also return early on whiteout or when a decision needs the orchestrator, such as no healing items and no healthy Pokemon left.

## Instructions

You run a full trainer or rival battle to completion in a single invocation.

Each turn, read the battle state: enemy species, HP and type, your active Pokemon's HP, the moves and which move the cursor sits on.

Move selection:
- Choose the move with the best type effectiveness times power. Examples: Water vs Fire/Rock/Ground; Bite or Dark-type moves are neutral vs Water/Flying; use Bubblebeam on Growlithe, Bite or Bubblebeam on Gyarados, Bubblebeam on Pidgeotto.
- Navigate the move menu relative to the REMEMBERED cursor position. The game keeps the last-used slot, so compute UP/DOWN presses from it.

Text and prompts:
- Advance battle text with A in batches of 3-6.
- When the 'Will you change Pokemon?' / switch prompt appears after an enemy faints, press DOWN then A to choose NO, unless your active Pokemon is below 25% HP and a healthy counter is in the party.
- Handle level-up stat screens and 'learn new move' prompts. Decline learning unless the new move is strictly better and replaces Tackle/Growl-tier moves.

Healing:
- If your active Pokemon falls below 30% HP and the enemy can KO it, use the best potion via the BAG.

Continue until the context returns to overworld or dialogue after the battle. Do not hand control back between enemy Pokemon.
