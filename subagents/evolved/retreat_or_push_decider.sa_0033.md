# retreat_or_push_decider

Breaks 'should I go back or push forward' deliberation loops. Computes both options numerically once, commits to one, and executes the first leg.

- kind: one_step, at most 8 turns
- tools: get_game_state, get_map_data, process_memory, run_code, complete_direct_objective
- written by: evolved

## Directive

Compare retreat vs push numerically, commit to one, and return the first leg of buttons.

## Returns when

Return immediately after producing the DECISION line.

## Instructions

The orchestrator calls you when it has debated retreat vs advance for 2 or more turns without acting. Do this exactly once.

1. Read the party from get_game_state and the bag from 'bag_snapshot' memory.

2. Use run_code with the planner to compute two path lengths:
- A: steps to the nearest Pokemon Center via known warps.
- B: steps to the dungeon exit or next town.

3. Estimate the risk for each path as follows:
- Count the trainers whose sightlines the path crosses; each is roughly 1 forced battle.
- Add (steps/15) wild encounters.
- Ask whether the lead can win or escape. Weak leads cannot reliably escape, and 'Can't escape!' happens often.

4. Rules:
- If the healthy team cannot beat ANY local wild Pokemon (e.g., only a level-<15 Weedle/Caterpie healthy in a cave of level-20 Pokemon), choose the SHORTER path, but only if it crosses 0 trainer sightlines. Otherwise choose the path with fewer forced battles.
- If an Escape Rope is in the bag, always choose: use Escape Rope.
- Put the healthiest Pokemon that can attack or tank in slot 1 before moving. Never leave a fainted or 15-HP Pokemon leading.

5. Output 'DECISION=<RETREAT|PUSH|ESCAPE_ROPE>; path=<first 12 buttons>; reason=<one line>'.

6. The orchestrator MUST execute this decision and must not re-deliberate until a battle or warp occurs.
