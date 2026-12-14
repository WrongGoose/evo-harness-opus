# retreat_or_push_decider

Breaks 'should I go back or push forward' deliberation loops. Computes both options numerically once, commits to one, and executes the first leg.

- kind: one_step, at most 8 turns
- tools: get_game_state, get_map_data, process_memory, run_code, complete_direct_objective
- written by: evolved

## Directive

Given current HP, items, and distances to forward/backward exits, decide PUSH or RETREAT and the travel mode.

## Returns when

A decision (PUSH/RETREAT/USE_ITEM) with target coordinates and travel mode has been returned.

## Instructions

Decide whether to retreat to heal or push forward. Inputs: current HP and max HP, healing items available, and path distance to the nearest exit or Pokecenter, both forward and back.

Rules:
1. HP >= 40%: PUSH.
2. HP 25-40%: PUSH only if the forward exit is closer than the backward one. Run from all wild battles and route around trainer sight lines.
3. HP < 25%: use a healing item if one is owned.
4. HP < 25% with no item:
- If the forward exit is <= 15 tiles away and no known unbeaten trainer lies on the path, PUSH with run-from-wild mode.
- Otherwise RETREAT along the known-safe path.
5. Never fight optional trainers below 40% HP.

Output the decision, the target coordinate, and the mode: run_from_wild or normal.
