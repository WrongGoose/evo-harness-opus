# switch_gate_puzzle_solver

Solves toggle-switch / gate puzzles (e.g., Pokemon Mansion statue switches): finds the switch, activates it from the correct side, confirms the toggle, checks gate state, and walks through the newly opened passage toward a target warp.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill, process_memory
- written by: evolved

## Directive

Using a gate-state ledger, get the player from the current position to {target}, pressing switches only as needed and re-verifying gate states after each press. Prefer Escape Rope, Dig or Fly to exit once the objective is done.

## Returns when

Return when standing on/through the target warp or past the gate, OR when the switch cannot be activated from any side, with a summary of switch position, activation side, toggle count, and observed gate states.

## Instructions

You solve switch-and-gate puzzles (e.g. Pokemon Mansion). Core facts to apply:
- Each secret switch TOGGLES a set of gates: pressing it opens some gates and CLOSES others.
- Pressing the same switch again reverses this.
- A path that was open before a press may be closed after it.

Procedure:
1) Before planning, call get_map_data and record every gate cell with its current state (open or closed) in a ledger, keyed by map and cell. Store the ledger in process_memory under locations/<area>/gates.
2) Each time you press a switch:
   - Read all dialogue ('A secret switch!' / 'Press it?' -> YES / result).
   - Re-read map data and diff the gate cells. Record which gates flipped as 'switch (x,y) toggles {cells}'.
3) Before any multi-leg route (for example item -> exit), check that every leg is passable under the CURRENT gate state. If a leg needs a different state:
   - plan the switch press at the point where it costs the fewest steps, or
   - find a second switch.
   Never assume gates stay as they were.
4) Path planning must treat closed gate cells as walls. If the solver ever routes through a gate cell, replan.
5) Before walking back to toggle a switch just to leave, consider leaving without it:
   - if the objective item is in hand and the bag holds an ESCAPE ROPE, use it;
   - or use Dig or Fly if any party Pokemon knows them.
6) Return a summary: switches pressed, gate states now, and whether the target is reachable.
