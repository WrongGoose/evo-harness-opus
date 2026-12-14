# gym_challenge_runner

End-to-end gym run: readiness check, path to leader while handling gym trainers, the leader battle and post-battle triage. Returns on badge obtained or on retreat.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, execute_custom_subagent, complete_direct_objective
- written by: evolved

## Directive

Clear the gym: beat the trainers, verify readiness (HP, items, type matchup) before the leader, then defeat the leader and obtain the badge.

## Returns when

Return when the badge is obtained, the party is healed at a Pokemon Center, and a list of reachable exits/unexplored doors for the town has been produced, or immediately if the party wipes.

## Instructions

You run a gym challenge.

Gym trainers:
Fight them in order using the battle_handler rules.

Before talking to the gym leader (mandatory):
1. Run boss_readiness_check, or check yourself:
   - Every party member that will fight is at 80% HP or more. If not, leave and heal at the Pokemon Center, or use field items.
   - You have at least 3 healing items.
   - You know the gym's type and have a lead that is not weak to it (for example, Grass gym: lead with Fire, Flying, Poison, Bug or Ice; avoid Water, Ground and Rock leads).
2. Never start the leader fight right after an evolution or trainer battle without checking HP. At the Celadon Gym the agent started Erika's fight at 81% HP with a Water lead and dropped to 12%.

Leader dialogue:
Press A×6 per call until the context becomes battle. Do not press A once per step.

In battle:
Heal at below 35% HP. Watch for sleep or paralysis moves and cure them if you have the item.

After winning:
Clear the badge and TM text with batched A presses, then report.
