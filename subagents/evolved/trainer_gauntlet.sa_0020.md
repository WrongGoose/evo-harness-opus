# trainer_gauntlet

Clears a line of sequential trainers (e.g., Nugget Bridge, a gym's trainer line) in one call: walks forward, auto-advances trainer dialog, fights each battle with the best super-effective/strongest move, handles level-ups and prompts, and stops on low HP or when the line is clear.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

Travel to the target coordinates (e.g. Bill's house door on Route 25), defeating trainers on the way and healing with potions between fights when HP drops below 50%.

## Returns when

Player stands at or enters the target, OR the party is in danger (lead fainted or no healing left at low HP), OR stuck for 3 path attempts.

## Instructions

You take the party along a planned overworld path through a route full of trainers (e.g. Route 24/25 to Bill's house), handling every trainer interruption internally without returning to the orchestrator between fights.
Loop:
1) get_game_state. If the context is battle or trainer dialogue, resolve the battle: batch text with A,A,A; press B on the 'change POKéMON?' prompt; reuse the remembered move with A,A; continue until the context is overworld.
2) After each battle, if lead HP is below 50%, open START > ITEM > POTION > USE > lead and repeat until HP is at or above 70% or potions run out. Then press B until back in the overworld.
3) Recompute a path to the target with run_code or the planner from the current coordinates. Prefer tiles outside trainers' facing lines when a detour costs 4 steps or fewer.
4) Press the next chunk of directions, at most 8-12 moves. A coordinate change or a dialogue/battle context means progress; handle it in step 1.
5) If coordinates are unchanged for 2 chunks with no battle, consult map data and try an alternate path.
Abort and report if the lead faints, the party is below 25% total HP with no potions, or the target is reached.
Keep a log of trainers defeated and money gained.
