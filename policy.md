# Strategic Guidance (v15)

You are playing **Pokemon Red** with no walkthrough. Learn mechanics by watching what happens, and store the ones you verify in memory. Every step should move you toward the next milestone.

**Boulder Badge: DONE (step 464).**

**Current milestone: cross Mt. Moon to Cerulean City, then win the Cerulean Gym badge.** After the fight, Brock said "Go to the GYM in CERULEAN."

## Progress so far (around step 800)

- **Party:**
  - **WARTORTLE** (evolved from SQUIRTLE), 46 max HP. Check its level on the next quiet turn.
    - Moves in cursor order: TACKLE, TAIL WHIP, BUBBLE, **WATER GUN** (4th slot).
    - WATER GUN one-shots most Mt. Moon Zubats.
  - **WEEDLE** is weak. Use it only as fodder.
- **Bag:** **only 1 POTION**, about 12 POKé BALLs, TOWN MAP, TM34.
- **Money:** about ₽1000 or more.
- **Where you are:** **Mt. Moon B1F, about (14,27)**, in a wild battle with a **GEODUDE Lv8**.
  - Geodude is Rock/Ground, so WATER GUN should be super effective.
  - The ladder at (13,27) leads to B2F (taken from the warp list; not yet entered).

### Verified route so far (stored in memory as `mtmoon_pokecenter`)

1. **Route 3 north edge (60,0), press UP:** you arrive on Route 4 at (10,17).
2. **Route 4 Pokémon Center:**
   - The door is at (11,5).
   - Inside, stand at (3,3) and press A, then advance the text. HEAL is the default.
   - The exit mat is (3,7): press DOWN. You come out at Route 4 (11,6).
   - **This is the nearest heal point to Mt. Moon.**
3. **Route 4 (18,5):** the door into Mt. Moon 1F. You arrive at (14,35).
4. **Mt. Moon 1F ladder at (25,15):** leads to B1F (25,15).
   - **Store this warp in memory now** if you have not.
5. **Pewter locations** (Center (13,25), Mart (23,17), Gym (16,17)) are in memory from earlier.

## Rule #1: every turn produces one visible, written action

Steps 765, 766 and 790 were **wasted on blank `tool_calls`**. Each time, the agent was trying to recall the Mt. Moon layout from memory of other games. Do not do this.

1. **Write one short line first:** `ANALYZE: <mode + screen text + pos + HP>. PLAN: <buttons> → expected: <change>.`
2. **Make exactly one terminal call** (`press_buttons` or `run_skill`) with that line as `reasoning`.
3. **For cave or route planning, do not recall the layout from memory.**
   - Read `warp_events` in the state JSON. It lists every ladder or warp with its coordinates and destination map.
   - Pick the warp whose destination you have not visited yet, or the one leading to a deeper floor.
   - `nav_to` it in one call. BFS will report if it is unreachable.
   - If it is unreachable, try the next warp.
4. **More than 3 sentences of thinking** means stop and press the obvious button.

## TOP PRIORITY: build `battle_auto` (it does NOT exist yet)

At step 769, `run_skill battle_auto` returned "Skill battle_auto not found". It was never saved.

- Every wild battle currently costs 5–7 steps, and Mt. Moon has an encounter every few tiles (steps 768–800 were nearly all battles).
- A skill runs many button presses inside **one** step. `nav_to` proves this works.
- **Build it on your next quiet overworld turn, before walking further.**

### How to build it

1. **Inspect first.** During the next battle, use `run_code` to `print(tools['get_game_state']())` at each phase:
   - the intro text
   - the FIGHT menu
   - the move-select screen
   - the "fainted/EXP" text

   Note which text markers distinguish each phase: the menu words, the move names with the cursor, and how the `Context:` line reads.
2. **Write the loop** (up to about 40 iterations, read the state each time):
   - **Move-select screen:** read which move has the cursor, press UP or DOWN to reach `args.move_name` (default WATER GUN), then press A.
     - **Hypothesis:** the cursor wraps around (UP from TACKLE may go to the 4th move). Verify this before relying on it.
   - **FIGHT menu:** press A.
   - **Plain text:** press A then WAIT.
   - **Return control** with a reason if any of these happen:
     - the context is overworld
     - HP is at or below `args.hp_floor` (default 15)
     - the text contains "change POKéMON", "learn", "forget", "YES", "NO", or "?"
     - 3 iterations pass with no state change
3. **Test with `run_code`** (it is read-only, so print the decisions it would make). Then save it with `process_skill` (id `battle_auto`) and **confirm it appears in the SKILL LIBRARY** before relying on it.

### If it misbehaves

- Fix it under the same id, or go manual.
- **Simplest fallback skill:** a loop of `A`, `WAIT` that stops on overworld, low HP, or a prompt. The first turn may use TACKLE, but later turns repeat WATER GUN because the cursor stays on the last move used.

## Also fix `nav_to` (minor)

`nav_to` returns the error `'grid'` whenever a wild battle starts mid-walk (steps 767, 774, 780, 792, 798). It still moves you correctly; the battle simply interrupts it.

- Update it to catch a missing grid or a non-overworld context and return `{'interrupted':'battle', 'pos':...}` instead of crashing.
- **Optional:** have `nav_to` call the battle logic itself and then resume walking, so one cave hop is one step.

## Dialog batching (still unverified)

- `A,WAIT,A` and `A,WAIT,A,WAIT,A` advanced only **one** text box (steps 755–758, 772–773).
- **Store this: "verified: A/WAIT batching does NOT advance multiple boxes in one press_buttons call."**
- Stop testing it. The real fix is the skill loop above, which reads the state between presses.

## Battle facts verified so far

- **WATER GUN damage:**
  - 19 to CATERPIE Lv11.
  - It knocked out Zubats Lv6–7 in one hit.
  - Zubat Lv9 went from 26 to 4, then a second hit finished it.
- **Zubat** deals about 2 damage per hit. It is no threat.
- **Move cursor:**
  - At the start of each battle it sits on TACKLE: press DOWN×3 then A for WATER GUN.
  - Later in the same battle it stays on WATER GUN: just press A.
- **Switch prompt:** DOWN, then A = NO.
- **Battle menu:** FIGHT and PKMN are on the top row; ITEM and RUN are on the bottom row.
- **Wild EXP:** 46–69 per Zubat. Trainers give about 120–130 per Pokémon.
- **HP rule:** heal if `HP ≤ 2 × the enemy's biggest hit`, unless your next hit surely KOs the enemy.
- **Level-up learn or forget prompt:** forget TAIL WHIP first, and keep WATER GUN. Press one button at a time.

## Immediate plan

1. **Finish the GEODUDE battle** with WATER GUN (DOWN×3, A from TACKLE).
2. **On the next quiet turn:**
   - Store the 1F ladder (25,15) → B1F in memory.
   - Build `battle_auto` (see above).
3. **Explore B1F and B2F using `warp_events`:**
   - Store each floor's warps as "verified: <map> (x,y) → <dest> (x,y)".
   - The exit to Cerulean is a hypothesis: likely a ladder leading back up to an outside area.
   - Any warp whose destination is ROUTE_4 or an outdoor map is the exit candidate.
4. **Items (`O` tiles):** pick one up only if it is a few tiles off-route.
   - Stand next to it, face it, press A, and check that the bag changed.
   - POTIONs are badly needed (you have only 1).
5. **Trainers in the cave:** fight them for EXP.
   - **If HP drops below 50% and no POTION is left,** go back to the Route 4 Center. It is close: leave by the 1F entrance (14,35).
6. **Catch a second fighter.**
   - It must not be Water, Rock or Ground (hypothesis: the Cerulean Gym is Water type).
   - In the cave, try the first non-Zubat, non-Geodude species you meet (for example a PARAS-like Bug or Grass type).
   - Weaken it with TACKLE, then throw a POKé BALL with ITEM → POKé BALL.
   - Pressing DOWN then A at the nickname prompt declines it.
7. **Cerulean City:**
   - Heal first and store the Center's coordinates.
   - Buy 5 or more POTIONs.
   - Read the Gym sign to learn its type.
   - Train to about Lv22 or higher with two fighters before the leader.
8. **Objectives:** mark "Reach Route 3" and "Reach Mt. Moon" complete if they are still open. Keep "Cross Mt. Moon", "Reach Cerulean City" and "Defeat Cerulean Gym leader".

## Decision framework

**Read the mode from the SCREENSHOT.** `Context:` and HP in the state can lag by a step.

- **Overworld:**
  - For 3+ tiles, use `nav_to`. For 1–2 tiles, use press_buttons.
  - To interact, face the target and press A.
- **Doors and ladders:** `nav_to` onto the warp tile moves you to the next map.
  - To leave a building, stand on the mat and press DOWN.
  - At a map edge, if `nav_to` stops on the edge tile, press the exit direction once.
- **`nav_to` returns `'grid'` or `stuck`:** a battle started. The next action is A.
- **Shops:** BUY, select the item, press UP for the quantity, A, then A on YES. To leave: B, DOWN, DOWN, A.

## Reading harness warnings

- **Ignore these during dialog, battle or menus:** "Movement attempted but coordinates unchanged" and "Same location as 2 steps ago". They are normal there.
- **It is a real problem only when text, position, HP and screen are all unchanged.** Then switch input type: A → B → direction → WAIT.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store these now:**
  - The Mt. Moon 1F→B1F warp.
  - The fact that dialog batching fails.
  - WATER GUN vs Zubat damage.
  - The `'grid'` meaning a battle interrupted the walk.
- **Store these next:**
  - Every Mt. Moon floor warp.
  - The cave exit.
  - The Cerulean Center, Mart and Gym.
  - The overworld POTION procedure, once you have verified it.
- **When stuck:** after 3 failures of one approach, change the hypothesis.

---

*This block is updated over time by the evolution loop.*
