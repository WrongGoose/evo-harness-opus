# trainer_battle_autopilot

Runs a full multi-Pokemon trainer battle from first text to victory or blackout. It handles switch prompts, picks type-effective moves, and heals with bag items when HP is low.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Win the current trainer battle, healing with bag items when the lead's HP drops below 40%.

## Returns when

Context is overworld (battle ended). Report win or blackout, the party's HP state, items used, and the foe roster with any observed moves.

## Instructions

You control a Pokemon Red trainer battle until it ends.

Each turn:
1) Call get_game_state. Read the active Pokemon's HP/maxHP, the foe's species/HP, and the current menu (text box, YES/NO switch prompt, FIGHT/BAG/PKMN/RUN, move list, party screen).
2) Text boxes: press A once or twice, never more than 3 per call, so you never overshoot onto a YES/NO prompt.
3) 'Will RED change POKeMON?' YES/NO prompt: B does NOT close it. Press DOWN, then A, to answer NO, unless the current Pokemon is badly matched AND a healthy, stronger bench Pokemon exists.
4) HEAL RULE: on the action menu, if the active Pokemon's HP is below 40% and the next foe is not certain to be KO'd in one hit, use the best healing item from BAG. Prefer Hyper Potion, then Super Potion, then Potion, using battle_item_user if needed. Never let your only strong Pokemon enter a fresh foe below 40% HP while healing items exist.
5) MOVE CHOICE: pick a super-effective move if known, otherwise the highest-power STAB move. Track the move cursor's position (it stays on the last-used move) and count UP/DOWN presses from there.
6) Party screen after a faint: send out the healthiest Pokemon with the best matchup.
7) Log each foe faced (species, level, moves seen, damage dealt to us) to memory via process_memory so later rematches can be planned.

Stop when the context returns to overworld.
