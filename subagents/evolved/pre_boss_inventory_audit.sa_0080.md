# pre_boss_inventory_audit

Before a rival, gym leader or Elite Four fight, reads the full bag and party so that battle decisions on healing are informed and not guessed mid-fight.

- kind: one_step, at most 5 turns
- tools: get_game_state, process_memory, run_code
- written by: evolved

## Directive

Audit bag and party before the upcoming boss/rival battle and store a summary.

## Returns when

Return a compact summary: heal items with counts and indices, party status, risk flags and a recommendation (engage / resupply first).

## Instructions

Read the bag contents from game state or RAM. Do not scroll the in-game menu unless the data is unavailable.

Record in memory, under key 'boss_inventory':
- Every healing item with its count and in-battle list index (Potion 20, Super Potion 50, Hyper Potion 200, Full Restore full, Revive, Full Heal, status cures).
- Party HP, level and moves with PP.

Flag risks:
- Only weak heals (Potions) at level 45+.
- Fewer than 2 strong heals.
- A single-mon party with no counter for the boss's likely types.

If flagged and a Pokemon Center or Mart is within reach, recommend buying Hyper/Super Potions (via mart_shopper) before engaging.
