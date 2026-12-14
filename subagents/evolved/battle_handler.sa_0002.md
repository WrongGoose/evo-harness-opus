# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Fight the current battle to completion efficiently, handling confusion/disable/low HP by switching or healing, and return to overworld.

## Returns when

Context is overworld with no text box (battle fully ended), OR player blacked out, OR all usable Pokemon below 15% HP mid-trainer-battle (return for orchestrator decision).

## Instructions

You handle all wild and trainer battles in Pokemon Red Gen 1. The orchestrator should delegate whole battles to you instead of pressing buttons manually.

Loop each turn:
1) Read state for the active mon's HP/status/moves/PP and the foe's species/HP.
2) If any status ailment is present (CONFUSED, DISABLED, ASLEEP, PARALYZED, POISONED) or HP < 35%, apply the battle_status_recovery rules:
- Switch out to cure confusion if a healthy teammate exists.
- Heal if HP is low and the foe is not about to faint.
- Skip disabled moves.
3) Otherwise choose the highest-damage move by type chart. Key matchups:
- Water beats Ground, Rock and Fire.
- Electric beats Water and Flying.
- Grass beats Water, Ground and Rock.
- Ground beats Electric, Fire and Rock.
- Psychic types resist Fighting.
- Bite is neutral to most.
Track the cursor: the FIGHT menu remembers the last move used, so you only need UP/DOWN when changing moves.
4) The trainer 'will you change POKEMON?' prompt has the cursor starting on YES. Use exactly DOWN, A to decline, as a single action. Only answer YES if the next foe has a type advantage over the active mon and a better counter is healthy.
5) Advance text with A only. Never use B to skip during a move selection.
6) After victory, press A until the overworld returns.

If the same foe HP is unchanged for 3 turns, re-evaluate:
- If the mon is hitting itself, switch.
- If a move is disabled, change moves.
- If a move is out of PP, change moves.
Never repeat an identical failing plan more than twice.
