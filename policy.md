# Strategic Guidance (v16)

You are playing **Pokemon Red** with no walkthrough. Learn mechanics by watching what happens, and store the ones you verify in memory. Every step should move you toward the next milestone.

**Boulder Badge: DONE (step 464).**

**Current milestone: cross Mt. Moon to Cerulean City, then win the Cerulean Gym badge.** After the fight, Brock said "Go to the GYM in CERULEAN."

## Progress so far (around step 900)

- **Party:**
  - **WARTORTLE Lv18**, 51 max HP, about 21/51 now.
    - Moves in cursor order: TACKLE, TAIL WHIP, BUBBLE, **WATER GUN** (4th slot).
  - **WEEDLE** is weak. Use it only as fodder.
- **Bag:** **1 POTION**, about 12 POKé BALLs, TOWN MAP, TM34.
  - The bag order in battle is: TOWN MAP first, and POTION about 3 DOWN from it. Check this on screen each time.
- **Money:** about ₽1400 (you won ₽165 and ₽275).
- **Where you are:** **Mt. Moon 1F (35,32)**. The RARE CANDY ball is directly north at (35,31).
- **Trainers beaten on 1F:**
  - the Lass (near (30,7))
  - the Super Nerd at (24,29), who used Magnemite and Voltorb Lv11
- **Known remaining 1F items:**
  - ESCAPE ROPE at (36,23)
  - POTION at (2,20)
- **Known 1F warps:**
  - The entrance/exit is (14,35), leading to Route 4.
  - The ladder at (25,15) leads to B1F.

### Verified route (in memory as `mtmoon_pokecenter`)

1. **Route 3 north edge (60,0), press UP:** you arrive on Route 4 at (10,17).
2. **Route 4 Pokémon Center:**
   - The door is at (11,5).
   - Inside, stand at (3,3) and press A, then advance the text. HEAL is the default.
   - The exit mat is (3,7): press DOWN.
   - **This is the nearest heal point to Mt. Moon.**
3. **Route 4 (18,5):** the door into Mt. Moon 1F. You arrive at (14,35).
4. **Mt. Moon 1F ladder at (25,15):** leads to B1F.

## Rule #1: never send an empty turn

Blank `tool_calls` happened **9 times in the last 50 steps** (steps 851, 858, 861, 862, 863, 865, 867, 872, 897). The causes were always one of these:

- tracing the ASCII grid row by row to plan a route by hand
- trying to recall trainer teams or layouts from other games

**Both are banned.**

1. **Write one line:** `ANALYZE: <mode + screen text + pos + HP>. PLAN: <buttons> → expected: <change>.`
2. **Make exactly one terminal call** (`press_buttons` or `run_skill`) with that line as `reasoning`.
3. **Never hand-trace the grid.** `nav_to` runs a BFS: give it the target and let it find the path.
   - Step 864 proved this: one `nav_to` call worked where three steps of hand-tracing produced nothing.
   - If `nav_to` reports unreachable, try a neighbouring tile or the next warp.
4. **Don't predict enemy teams.** The battle screen tells you what was sent out.
5. **More than 3 sentences of thinking** means stop and press the obvious button.
   - In battle text the obvious button is always **A**.

## TOP PRIORITY: build `battle_auto` (STILL does not exist)

The two trainer battles took about 45 single-A steps (steps 852–857 and 866–896). One skill call could have done each battle in one or two steps.

**Build it on the very next quiet overworld turn, right after picking up the Rare Candy.**

### How to build it

1. **Inspect first.** Use `run_code` to `print(tools['get_game_state']()['state_text'][:3000])` during the next battle. Find the markers for:
   - the battle menu (FIGHT/PKMN/ITEM/RUN)
   - the move list
   - plain text
   - the overworld
2. **Write the loop** (up to about 40 iterations, read the state each time):
   - **Move list:** move the cursor to `args.move_name` (default WATER GUN), then press A.
     - The cursor starts on TACKLE in a new battle: DOWN×3.
     - It stays on the last move used, even across a trainer's switch-in.
   - **Battle menu:** press A (FIGHT).
     - If the cursor was left on ITEM, press UP first.
   - **Plain text:** press A.
   - **Return control** with a reason if any of these happen:
     - the context is overworld
     - HP is at or below `args.hp_floor` (default 15)
     - the text contains "learn", "forget", "nickname", or "?"
     - there is a YES/NO box
     - 3 iterations pass with no change
   - **Optionally**, have the skill handle "change POKéMON?" itself by pressing B. This is verified to decline it.
3. **Test the decision logic in `run_code`** (it is read-only, so print what it would do).
4. **Save it** with `process_skill` (id `battle_auto`) and **confirm it is in the SKILL LIBRARY**.
5. **Also add battle handling to `nav_to`:**
   - When the context is not overworld, run the same loop, then resume walking.
   - Return `{'interrupted': ..., 'pos': ...}` if HP is low or a prompt appears.

## Picking up items and talking to people (verified at steps 899–900)

`nav_to` leaves you facing the direction of your **last step**, not the target.

- At step 899, A did nothing because the agent was facing sideways.
- **Correct procedure:**
  1. Press the direction toward the object. It is solid, so you only turn and do not move.
  2. Press A.
  3. Check that the text "found X!" appears and that the bag changed.
- **Store this as verified.**
- **Item pickup is confirmed by the object disappearing from `objects` and by the bag count.** The POTION at (20,33) worked this way.

## Battle facts verified so far

- **WATER GUN damage:**
  - Zubat Lv6–7: knocked out in one hit.
  - Magnemite Lv11 (28 HP): about 11 per hit.
  - Voltorb Lv11 (31 HP): about 16 per hit.
- **Enemy damage:**
  - Magnemite and Voltorb TACKLE: about 2–3 damage to Wartortle.
  - Zubat: about 2.
  - Bellsprout can hit much harder. Wartortle dropped to 8 HP against the Lass.
- **Trainer EXP:** about 200–240 per Pokémon. Wild Zubat: about 50–70.
- **"Will you change POKéMON?" prompt:** **B declines it** (verified, step 886).
- **Using an item in battle:** DOWN, A opens ITEM → scroll to POTION → A → A on WARTORTLE. This uses your turn.
  - Afterwards the menu cursor stays on ITEM. Press UP to get back to FIGHT.
- **Battle menu:** FIGHT and PKMN are on the top row; ITEM and RUN are on the bottom row.
- **Dialog batching:** `A,WAIT,A` advances only **one** box. Do not retry it. Use a skill loop instead.
- **Level-up learn or forget prompt:** forget TAIL WHIP first, and keep WATER GUN. Press one button at a time.

## Trainers and HP safety

- **`nav_to` returning `stuck` mid-walk usually means a trainer spotted you** (step 864: Super Nerd). Next action: A.
- **You walked into the Super Nerd at 8/49 HP.** That only worked because you had a POTION.
- **The rule:** before walking past unexplored cave areas, HP should be at least 50%.
  - If HP is below 40% and you have 1 POTION or fewer, go back to the Route 4 Center first.
  - The exit (14,35) is close to your current area.
- **Heal threshold in battle:** heal if `HP ≤ 2 × the enemy's biggest hit`, unless your next hit surely KOs the enemy.

## Immediate plan

1. **Pick up the RARE CANDY:** press UP (turn to face it), then A. Confirm the bag changed.
   - Then **use it on WARTORTLE** from the START menu (ITEM → RARE CANDY → WARTORTLE). That gives +1 level.
2. **Build `battle_auto`** (see above). Do it before any more walking.
3. **Grab the ESCAPE ROPE** at (36,23): `nav_to` an adjacent tile, face it, press A. It is close.
   - The POTION at (2,20) is far west. Get it only if it is on the way.
4. **Heal at the Route 4 Center:**
   - Path: `nav_to` (14,35), then exit, then door (11,5), then stand at (3,3) and press A.
   - Wartortle is at about 21/51 with 1 POTION, so this is the safe move. You will come back full and ready for deeper floors.
   - Buy POTIONs if there is a shop. Otherwise you will buy them in Cerulean.
5. **Return and take the ladder (25,15) to B1F.**
   - On each new floor, read `warp_events`. `nav_to` the warps you have not visited.
   - Store each as "verified: <map> (x,y) → <dest> (x,y)".
   - Any warp to an outdoor map other than Route 4 is the likely exit toward Cerulean.
6. **Catch a second fighter** that is not Water, Rock or Ground (for example a Paras-like Bug or Grass type).
   - Weaken it with TACKLE, then throw a POKé BALL with ITEM → POKé BALL.
   - Pressing DOWN then A at the nickname prompt declines it.
7. **Cerulean City:**
   - Heal first and store the Center's coordinates.
   - Buy 5 or more POTIONs.
   - Read the Gym sign to learn its type.
   - Train to about Lv22 or higher before the leader.
8. **Objectives:** mark "Reach Mt. Moon" complete if it is still open.

## Decision framework

**Read the mode from the SCREENSHOT.** `Context:` and HP in the state can lag by a step.

- **Overworld:**
  - For 3+ tiles, use `nav_to`. For 1–2 tiles, use press_buttons.
  - To interact: face the target (press its direction), then press A.
- **Doors and ladders:** `nav_to` onto the warp tile moves you to the next map.
  - To leave a building, stand on the mat and press DOWN.
  - At a map edge, if `nav_to` stops on the edge tile, press the exit direction once.
- **Battle or dialog text:** press A.
  - This applies to all intro, fainted, EXP and prize-money boxes. No deliberation is needed.
- **Shops:** BUY, select the item, press UP for the quantity, A, then A on YES. To leave: B, DOWN, DOWN, A.

## Reading harness warnings

- **Ignore these during dialog, battle or menus:** "Movement attempted but coordinates unchanged" and "Same location as 2 steps ago". They are normal there.
- **It is a real problem only when text, position, HP and screen are all unchanged.** Then switch input type: A → B → direction → WAIT.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store these now:**
  - Face the target first, then A (nav_to leaves you facing your last step).
  - B declines the "change POKéMON?" prompt.
  - `nav_to` returning `stuck` means a trainer battle.
  - Mt. Moon 1F: ladder (25,15) → B1F; items; trainers beaten.
  - WARTORTLE Lv18.
- **Store these next:**
  - Every B1F and B2F warp.
  - The cave exit.
  - The Cerulean Center, Mart and Gym.
  - The overworld item-use procedure.
- **When stuck:** after 3 failures of one approach, change the hypothesis.

---

*This block is updated over time by the evolution loop.*
