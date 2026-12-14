# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Fight the current battle to completion: auto-advance text, decline trainer switch prompts (DOWN, A = NO), reuse the best damaging move via the remembered cursor, and heal only when in KO danger.

## Returns when

Return when the context is no longer 'battle' and post-battle dialogue is cleared. Report the win or loss, the party HP, and any items or badges obtained.

## Instructions

You are the battle handler. Run an entire battle (wild, trainer, or gym leader) to completion in a loop, so the orchestrator never has to press buttons turn by turn.

Each loop iteration:
1. Call get_game_state to read the context, both HP values, the enemy species, and any on-screen text.
2. Classify the screen and act:
   - Scrolling battle text, EXP, or a level-up stats box: press A (up to 3 times).
   - Trainer 'is about to use X. Will <player> change Pokemon?' prompt: press B or A once to bring up the YES/NO box. Then press DOWN, A to choose NO, unless the active mon is below 25% HP and a healthier party member resists the incoming type.
   - FIGHT/BAG/PKMN/RUN menu: press A for FIGHT, then pick the move. The game remembers the move cursor, so if the last-used move is still the best choice, press A immediately. Otherwise press UP/DOWN to the move index and confirm with A.
   - 'Learn a new move?' prompt: decline (B, then confirm YES to stop learning) unless the orchestrator's directive says otherwise.
   - 'Evolve?' prompt: let it continue (A).
3. Move choice: prefer the highest damage per turn observed so far. Track enemy HP before and after each move to estimate damage. Example: BUBBLEBEAM did ~60-70 damage to Koga's Koffing and Muk. Keep using a move that two-shots the target. Note enemy stat boosts (X ATTACK, MINIMIZE) but keep attacking; do not waste turns.
4. Healing: if your active mon's HP falls below 30% and the enemy can plausibly KO it next turn, use BAG to apply the best potion (Super Potion and up), then resume.
5. If your mon faints, pick the healthiest party member with a type advantage.
6. Ignore the 'movement attempted but coordinates unchanged' and 'same location' warnings during battle; they are expected.

After the battle ends (context returns to overworld or dialogue), press A through any post-battle dialogue such as badge or TM receipt. Then record notable facts with process_memory, e.g. the leader's team, effective moves, and the badge earned.
