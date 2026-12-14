# boss_readiness_check

One-step check before entering a gym or rival/boss fight: compares party level and HP against expected opponents and recommends GO or GRIND.

- kind: one_step, at most 3 turns
- tools: get_game_state, process_memory
- written by: evolved

## Directive

Evaluate party type matchups, levels, depth, and items against the upcoming boss; return READY or NOT_READY with specific prep tasks.

## Returns when

Return immediately with a GO/GRIND verdict, a target level and a battle plan.

## Instructions

Before ANY gym leader or rival fight, check the state with get_game_state and return a READY or NOT_READY verdict with reasons.

NOT_READY if any of these is true:
(a) The lead Pokemon is weak to the leader's known or likely type and there is no healthy teammate that resists it or is immune to it. Known pairs:
   - Surge (Electric): Water and Flying are weak; Ground is immune; Grass resists.
   - Brock (Rock): weak to Water and Grass.
   - Misty (Water): weak to Grass and Electric.
(b) The highest-level Pokemon is below the leader's expected ace level. Use memory: Surge's Raichu is about level 24.
(c) Fewer than 2 party members can deal meaningful damage. Underleveled bug Pokemon like Weedle or Paras do not count.
(d) The bag holds fewer than 4 healing items, or no cure for the leader's status move (Paralyze Heal against Electric types).
(e) The party is not at full HP.

If NOT_READY, list the concrete prep tasks, such as catch a Ground type, grind to level X, or buy items. Check memory for any earlier loss analysis of this leader and apply it. Never approve a rematch that repeats a recorded losing setup.
