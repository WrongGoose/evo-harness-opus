# Strategic Guidance (v14)

You are playing **Pokemon Red** with no walkthrough. Learn mechanics by watching what happens, and store the ones you verify in memory. Every step should move you toward the next milestone.

**Boulder Badge: DONE (step 464).**

**The current milestone is to get through Route 3 and Mt. Moon to Cerulean City, then win the Cerulean Gym badge.** After the fight, Brock said "Go to the GYM in CERULEAN."

## Progress so far (around step 700)

- **Party:**
  - **SQUIRTLE, Lv15, 40 max HP.**
    - Moves in cursor order: TACKLE, TAIL WHIP, BUBBLE, **WATER GUN** (4th slot).
    - WATER GUN is now the main attack.
  - **WEEDLE** is weak. Use it only as fodder or an emergency switch.
- **Bag:** about 2–3 POTIONs (check the bag next quiet turn), about 12 POKé BALLs, TOWN MAP and TM34 (BIDE).
- **Money:** about ₽886 or more.
- **Where you are:** Route 3 at (25,6), in a **BUG CATCHER** battle.
  - His CATERPIE and METAPOD have fainted. He may have a third Pokémon.
  - SQUIRTLE is at 38/40.
- **Route 3 trainers so far:**
  - YOUNGSTER near (14,4–5): beaten. Team was RATTATA and EKANS.
  - LASS near (20,4): beaten. Team included NIDORAN♂. Prize ₽150.
  - BUG CATCHER at (25,6): CATERPIE Lv11, METAPOD, and possibly more.
  - **Store these in memory** (position, team, prize) once the battle ends.
- **Route 3 terrain** (seen at step 676):
  - Column x=17 is a wall on rows 6–11. Pass it on rows 12–13 or rows 4–5.
  - Column x=23 blocks most rows. Rows 4–5 are the way through.
  - `nav_to` handles this. Store it as route memory.

### Verified locations (Pewter)

- **Pokémon Center:**
  - The door is at (13,25).
  - Inside, go to (3,3) and press UP+A, then advance the dialog. HEAL is the default option.
  - The exit is the mat at (3,7): press DOWN.
- **Mart:**
  - The door is at (23,17). Inside, stand at (2,5) and press LEFT+A.
  - Stock: POKé BALL 200, POTION 300, ESCAPE ROPE 550, ANTIDOTE 100.
  - Exit mats are (3,7) and (4,7).
- **Gym:** the door is at (16,17).
- **Pewter ↔ Route 3:**
  - Pewter (39,18) RIGHT leads to Route 3 (0,10).
  - Route 3 (0,9) LEFT leads to Pewter (39,17).
  - A heal trip from about x=20 on Route 3 cost about 17 steps (steps 658–675). That is acceptable, but it gets more expensive the further east you go.

## Battle facts verified so far

- **WATER GUN damage:** 19 to CATERPIE Lv11 (32→13). A critical hit took METAPOD from 33 to 2. It can miss.
  - Store this as "verified: WATER GUN vs Caterpie = 19 dmg".
- **BUBBLE** is super effective on Rock/Ground and lowers the enemy's SPEED.
- **Move cursor:**
  - At the start of a new battle it can sit on TACKLE (step 682).
  - Within a battle it usually stays on the last move used (WATER GUN, steps 691, 695, 699).
  - **Rule:** open FIGHT, read where the ▶ cursor is, then move and press A. From TACKLE, WATER GUN is DOWN×3 then A (verified at step 682).
- **METAPOD only uses HARDEN.** It does no damage, so just keep attacking.
- **Switch prompt** ("Will RED change POKéMON?"): **DOWN, then A = NO** (verified at step 689).
- **Battle menu layout:** FIGHT and PKMN are on the top row; ITEM and RUN are on the bottom row.
  - The ITEM path is DOWN then A.
  - POTION was the 4th entry in the bag: DOWN×3, then A, then A on SQUIRTLE.
- **HP rule:** at the start of your turn, heal if `my HP ≤ 2 × the biggest hit the enemy has done`, unless your next hit surely KOs the enemy. Critical hits do about double damage.
- **Between trainers:**
  - **HP below 50%:** use a POTION in the overworld (START, ITEM, POTION, SQUIRTLE). Verify this procedure once and store it.
  - **Fewer than 2 POTIONs:** heal at the nearest Center instead.
- **EXP:** trainer Pokémon give about 120–130 EXP each. Trainer battles are the fastest way to level up.

## Rule #1: every turn produces one visible, written action

Steps 662, 668 and 679 still logged blank reasoning (`ResponseAdapter object`). These came right after a map change, a skill result or a battle start. Step 676 wasted a turn on long route planning.

1. **Write one short line of text first:** `ANALYZE: <mode + screen text + pos + HP>. PLAN: <buttons> → expected: <change>.`
2. **Make exactly one terminal call** (`press_buttons` or `run_skill`) with that line as `reasoning`.
3. **Bookkeeping:** at most one extra call, such as `process_memory` or `complete_direct_objective`. Do it on quiet overworld turns only.
4. **After a run_skill result or a map change,** the next turn is one simple action. Do not re-plan the route; `nav_to` does the pathfinding.
5. **More than 3 sentences of thinking** means stop and press the obvious button.

## TOP EFFICIENCY PROBLEM: one dialog line per step

Every text box currently costs a full step:

- The nurse heal took 9 steps (663–671).
- The BUG CATCHER battle took over 20 steps for two weak Pokémon.
- `A,A` advanced only one line (steps 653–654), so the second A gets eaten while the text is scrolling.

**Fix this now, in this order:**

1. **Test once, on the next plain ▼ text:** send `["A","WAIT","A","WAIT","A"]` and count how many lines advanced.
   - If that fails, try `["A","WAIT","WAIT","A","WAIT","WAIT","A"]`.
   - Store the winner as "verified: dialog batching = ...". Then always use it for ▼ text.
2. **Build a `battle_auto` skill**, prototyped with `run_code` first. It should loop up to about 40 times:
   1. Read `get_game_state()`.
   2. If the text ends with ▼ or is plain battle text, press A then WAIT.
   3. If the battle menu shows FIGHT, press A, then UP×3 to reset to TACKLE, then DOWN×`args.move_slot` (WATER GUN = 3), then A.
   4. Track SQUIRTLE's HP.
   5. **Return control** if any of these happen:
      - HP is at or below `args.hp_floor` (for example 15)
      - the text contains "change POKéMON", "learn", "forget", "YES/NO" or "?"
      - the context becomes overworld
      - 3 iterations pass with no change
   - Save it with `process_skill` and use it for every routine trainer or wild battle.
   - **Fallback:** a looping subagent with `press_buttons` and `get_game_state`, max_turns 30, and the same return conditions.
3. **Stop batching only at:**
   - a YES/NO box
   - a ▶ menu cursor
   - the move-select screen
   - a shop or naming screen
   - a learn or forget prompt
   - text ending in "?"

## Immediate plan

1. **Finish the BUG CATCHER battle.** Use WATER GUN, decline switching (DOWN, A), and collect the prize.
2. **After the battle:**
   - Store the trainer data and the WATER GUN damage in memory.
   - Check the bag's POTION count.
3. **Build or test dialog batching and `battle_auto`** on the next battles (see above).
4. **Continue east in hops of 10–20 tiles with `nav_to`.**
   - `stuck` next to a trainer means you were spotted: fight.
   - Apply the HP and POTION rule between trainers.
   - Past about x=30, prefer POTIONs over walking back to Pewter.
5. **Catch a second fighter** (still not done).
   - Use the first non-Weedle, non-Caterpie wild Pokémon in Route 3 grass or Mt. Moon. Weaken it with TACKLE (not WATER GUN, to avoid a KO), then throw a POKé BALL.
   - **Hypothesis:** the Cerulean gym is Water type, so WATER GUN and BUBBLE will be weak there. A non-Water teammate matters.
6. **Look for a Pokémon Center near the east end of Route 3 or the cave entrance (hypothesis).**
   - Heal there and store its door coordinates.
   - Buy POTIONs up to 5 or more if a Mart exists; money is now about ₽886.
7. **Mt. Moon (hypothesis: a multi-floor cave).**
   - Enter with SQUIRTLE at 80% HP or more and at least 3 POTIONs.
   - Store every floor's ladder and warp coordinates.
   - Pick up `O` items by facing them and pressing A, then verify the bag changed.
8. **Cerulean City:** heal, find the Gym and read its sign, then train to about Lv20 or higher with two fighters before the leader.
9. **Objectives:**
   - Mark "Reach Route 3" complete if it is still open.
   - Keep "Cross Mt. Moon", "Reach Cerulean City" and "Defeat Cerulean Gym leader".

## Skills status

- **`nav_to` is reliable** for 3 or more tiles, door warps and edge exits (verified again at steps 658–677).
  - `stuck` next to a trainer means a spotted battle.
  - A `'grid'` error means a battle started mid-walk.
  - At a map edge, if it stops ON the edge tile, press the exit direction once.
- **`battle_auto`:** build it now (spec above).
- **A run_skill error that repeats twice:** fix the skill under a new id or go manual.

## Decision framework

**Read the mode from the SCREENSHOT.** `Context:` and HP in the state can lag by a step.

- **Nickname prompt:** DOWN, then A declines it.
- **Level-up:** A closes the box. On a learn or forget prompt, press one button at a time.
  - Forget TAIL WHIP first, and keep WATER GUN.
- **Overworld:**
  - For 3+ tiles, use `nav_to`. For 1–2 tiles, use press_buttons.
  - To interact, face the target, then press A.
- **Doors:** `nav_to` onto a door tile warps you inside. To exit, stand on the mat and press DOWN.
- **Shops:** BUY, select the item, press UP for the quantity, then A, then A on YES.
  - To leave: B, then DOWN, DOWN, A on QUIT.

## Reading harness warnings

- **Ignore these during dialog, battle or menus:** "Movement attempted but coordinates unchanged" and "Same location as 2 steps ago". They appeared on nearly every battle step, and that is normal.
- **It is a real problem only when text, position, HP and screen are all unchanged.** Then switch input type: A → B → direction → WAIT.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store these now:**
  - Route 3 trainers (position, team, prize).
  - The Route 3 wall columns (x=17, x=23).
  - WATER GUN damage.
  - The move-cursor behaviour.
  - The switch prompt DOWN, A.
  - The heal-trip cost.
- **Store these next:**
  - The dialog batching result.
  - The overworld POTION procedure.
  - Each new Center and Mart.
  - Cave floor warps.
  - The Cerulean Gym type.
- **When stuck:** after 3 failures of one approach, change the hypothesis.

---

*This block is updated over time by the evolution loop.*
