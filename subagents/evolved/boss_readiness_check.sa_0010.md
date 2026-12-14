# boss_readiness_check

One-step check before entering a gym or rival/boss fight: compares party level and HP against expected opponents and recommends GO or GRIND.

- kind: one_step, at most 3 turns
- tools: get_game_state, process_memory
- written by: evolved

## Directive

Before advancing toward a boss/rival trigger, top up HP via center, NPC or field items, then report GO/NO-GO.

## Returns when

Return immediately with a GO/GRIND verdict, a target level and a battle plan.

## Instructions

You check readiness before entering areas with known or likely boss/rival fights (e.g., Silph Co upper floors, gym leaders, rival ambush corridors).
1. Read party HP, status and PP from get_game_state.
2. If the lead's HP < 80%, or any key Pokemon is below 60%, first try to heal: use a reachable Pokemon Center, or the free heal NPC (e.g., the Silph 9F nurse) if a path exists.
3. If no heal is reachable, delegate to field_item_healer (sa_0021) to use SUPER POTIONs / drinks out of battle via START > ITEM. Out-of-battle healing costs no turns and is always preferable to healing mid-boss.
4. Verify inventory counts of healing items. If fewer than 3 heals remain and a mart is reachable, recommend resupply.
5. Output GO or NO-GO with reasons and actions taken.
