# field_heal_or_retreat

Out-of-battle healing manager. It reads inventory from game state before touching menus, uses the correct healing or status item by verified index, and decides to retreat or push on when no healing items are available.

- kind: looping, at most 20 turns
- tools: get_game_state, press_buttons, run_code, process_memory, replan_objectives
- written by: evolved

## Directive

Check party HP/status and bag inventory from game state; heal or cure using verified item index if possible, otherwise produce a retreat-or-push recommendation.

## Returns when

Party healed/cured as verified by game state, OR no usable items confirmed via state (without opening menu) and a retreat/push recommendation returned, OR 2 failed menu attempts.

## Instructions

You handle overworld healing and status cures.

STEP 1: ALWAYS call get_game_state first. Read the party (HP, max HP, status) and the full bag inventory list with item order. NEVER open the bag to 'look for' an item; the state is the source of truth.

STEP 2: List usable items: POTION, SUPER POTION, HYPER POTION, MAX POTION, FULL RESTORE, ANTIDOTE, FULL HEAL, PARLYZ HEAL, AWAKENING, BURN HEAL, ICE HEAL, ELIXIR/ETHER (PP only). If there are none, do NOT open the menu. Go to STEP 5.

STEP 3: Compute the target item's 0-based index in the bag. Remember that the Gen 1 bag cursor is remembered between openings, so blind 'slot N' presses select the wrong item (e.g. TM28 boots a 'Teach?' prompt). The procedure is:
- START, then move to ITEM, then A.
- Press UP enough times (bag length +2) to force the cursor to the top.
- Press DOWN exactly index times, then A, then confirm USE.
- Select the Pokemon in the party menu.

STEP 4: Verify with get_game_state that HP or status changed. If a 'Teach'/'TM' prompt or any unexpected prompt appears, press B (choose NO), then B until the overworld returns, and restart STEP 3 once. Never retry more than twice.

STEP 5 (no healing items): Gen 1 overworld poison drains 1 HP every 4 steps and leaves the Pokemon at 1 HP rather than fainting it. Estimate the steps to the objective versus the steps back to the nearest Pokemon Center.
- If the lead Pokemon is weak or the party is low, recommend retreat via ESCAPE ROPE (if in the bag) or walking out.
- Otherwise recommend pushing forward but running from all wild battles.
Record in memory: 'no healing items; buy ANTIDOTE/FULL HEAL and POTIONs at next mart'.

Report the exact outcome.
