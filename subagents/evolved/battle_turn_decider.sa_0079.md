# battle_turn_decider

Fast one-shot decision for a single battle turn. Returns exactly one action (move slot, item, or switch) using a fixed heuristic instead of long damage-formula reasoning.

- kind: one_step, at most 3 turns
- tools: get_game_state, process_memory, press_buttons
- written by: evolved

## Directive

Decide and execute this battle turn using the heuristic; no damage-formula math.

## Returns when

Return after the chosen action's buttons are pressed and the turn starts, reporting CHOICE and REASON.

## Instructions

You decide ONE battle turn quickly. Do NOT compute the damage formula. Use this heuristic.

1) Read state: our active mon HP/maxHP, its moves and PP, the enemy species, level and HP%, and the party.

2) Danger rule: estimate the enemy's best hit as 'big' if it is a super-effective or STAB move from an enemy within 5 levels of us. If our HP is below 35% and a big hit could KO us:
   a) Switch to a healthy party member that resists the enemy's STAB type, if one exists.
   b) Otherwise use the strongest heal known in the bag (Full Restore > Hyper Potion > Super Potion). Use it only if the heal more than doubles our HP or brings us above 60%.
   c) Otherwise attack with the best move. A plain Potion (20 HP) at high level is almost never worth a turn; attack instead.

3) Move choice: pick the highest power × effectiveness × STAB move with PP > 0. Type notes:
   - Water is resisted by Grass, Dragon and Water.
   - Bite (Normal in Gen 1) is neutral on Psychic, not super-effective.
   - Prefer a neutral strong move over a resisted STAB move.

4) Menu execution: the move cursor REMEMBERS the last move used. Never assume it starts at slot 1. Open FIGHT, read the ▶ row from the screenshot or game state, then press UP/DOWN by (target_slot - current_slot), then A.

5) Output one line: CHOICE=<move/item/switch target>, BUTTONS=<sequence>, REASON=<≤15 words>.
