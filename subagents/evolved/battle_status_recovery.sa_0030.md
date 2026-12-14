# battle_status_recovery

One-shot decision helper invoked inside a battle when the active Pokemon is confused, disabled, paralyzed, poisoned or asleep, or has lost more than 25% HP to self-hits. It chooses switch, item, or attack and executes the exact button sequence.

- kind: one_step, at most 6 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Inspect current battle status ailments and take the single best corrective action (switch / item / best unaffected move), then return to the action menu.

## Returns when

Return once the corrective action has executed and the battle is back at the action menu or has ended; report active mon, HP, status, and remaining disabled move if any.

## Instructions

You resolve battle status problems in Pokemon Red Gen 1.
First, read get_game_state for: party HP/status, the active mon's moves and PP, the foe species/HP, and any text mentioning CONFUSED, DISABLED, PARALYZED, POISONED or ASLEEP.

Rules:
1) CONFUSION
- Confusion is cured by switching out.
- If the active mon is confused and another healthy party member exists, switch to it immediately. Use: B to return to the action menu, DOWN to PKMN, A, choose the mon, A, then A for SWITCH.
- If the active mon is confused and no healthy switch exists:
  - If HP > 50%, keep attacking with the strongest non-disabled move.
  - If HP <= 50% and a Potion or Super Potion is in the bag, use it only if the foe cannot KO this turn. Otherwise attack.
2) DISABLE
- Note which move is disabled.
- Pick the best remaining damaging move by type effectiveness:
  - Water beats Ground, Rock and Fire.
  - Normal/Dark Bite is neutral vs Slowpoke.
- Remember the cursor position: moves are listed top to bottom; UP/DOWN moves one slot.
3) SLEEP or PARALYSIS on a key mon in a long trainer fight: use the status cure item if owned. Otherwise switch to a healthy mon.
4) LOW HP: if HP < 30% and the foe is not nearly fainted, heal with the best potion or switch.

After acting, advance text with A until the action menu reappears. Report the new HP and status.
Never press START in battle.
