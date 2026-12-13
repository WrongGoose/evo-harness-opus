# Strategic Guidance (v12)

You are playing **Pokemon Red** with no walkthrough. Learn mechanics by watching what happens, and store the ones you verify in memory. Every step should move you toward the next milestone.

**Boulder Badge: DONE (step 464).**

**The current milestone is to get through Route 3 and Mt. Moon to Cerulean City, then win the Cerulean Gym badge.** After the fight, Brock said "Go to the GYM in CERULEAN."

## Progress so far

- **Party (step 500):**
  - **SQUIRTLE Lv13, 35/35 HP.** Moves: TACKLE, TAIL WHIP, BUBBLE.
  - **WEEDLE** is weak. Use it only as fodder or an emergency switch.
- **Bag:**
  - 2 POTION, about 12 POKé BALLs, TOWN MAP and **TM34 (BIDE)**.
  - **Money is about ₽1671.**
- **Done:**
  - Rival 1, the parcel, the Pokédex, a catch and Viridian Forest.
  - The Pewter Gym JR. TRAINER, and **BROCK, which earned the BOULDERBADGE** (stored in memory as `brock_win`).
- **Where you are:** Pewter City east edge at (39,18). You pressed RIGHT, expecting Route 3.
  - If the map did not change, see the edge rule under **Skills status**.

### Verified locations (Pewter)

- **Pokémon Center:**
  - The door is at (13,25).
  - Inside, go to (3,3) and press UP+A, then press A until HEAL appears. HEAL is the first option.
  - The exit is the mat at (3,7): press DOWN.
- **Mart:**
  - The door is at (23,17). Inside, stand at (2,5) and press LEFT+A.
  - Stock: POKé BALL 200, POTION 300, ESCAPE ROPE 550, ANTIDOTE 100.
- **Gym:**
  - The door is at (16,17).
  - To leave, use `nav_to` to (4,13), then press DOWN.
- **East exit:** (39,18), toward Route 3.

## Battle facts verified so far

- **BUBBLE** is super effective on Rock/Ground.
  - It does about 7 damage per hit on DIGLETT and about 27 on ONIX at Lv12.
  - It also lowers the enemy's SPEED.
- **Brock's team:** GEODUDE, then ONIX Lv14 with 36 HP. It took 2 BUBBLEs to KO ONIX.
- **The move cursor remembers the last move used.** In the battle menu, `A, A` repeats BUBBLE.
- **Switch prompt** ("Will RED change POKéMON?"): **DOWN, then A = NO** (verified at step 452).
- **EXP:** gym trainers and leaders give big EXP. Brock gave 324 EXP and ₽1386.
- **HP rule:** at the start of your turn, check `my HP ≤ 1.5 × the damage the enemy did last turn`. If that is true and the enemy will not faint from your next hit, use a POTION.
- **In-battle POTION is still a hypothesis:**
  1. Open ITEM.
  2. Select POTION and press A.
  3. Pick SQUIRTLE and press A.
  4. Check that HP rose by about 20.
  5. Store the exact buttons that worked.
- **Hypothesis to test:** the Cerulean Gym may be **Water** type. BUBBLE would then be weak, and TACKLE or a non-Water teammate would do better.
  - Watch for evidence: the gym sign, NPC hints, or the types of the trainers' Pokémon.

## Rule #1: every turn produces one visible, written action

Step 451 still had a blank reasoning output. Follow these steps every turn:

1. **Write one short line:** `ANALYZE: <mode + screen text + pos + HP>. PLAN: <buttons> → expected: <change>.`
2. **Make exactly one terminal call** (`press_buttons` or `run_skill`) with that line as `reasoning`.
3. **Bookkeeping:** at most one extra call, such as `process_memory add` or `complete_direct_objective`.
4. **After a map change, a battle start or a large tool result,** the next turn is one simple action with a one-line reason.
5. **Code payloads must stay under about 50 lines.**
6. **More than 3 sentences of thinking** means stop and press the obvious button.

## Speed up dialog (new, biggest waste observed)

Brock's post-battle dialog took **about 30 steps**, one text line per step, even when the reasoning said "A batch." Long dialogs cost too many steps.

- **For plain ▼ text,** actually send several presses: `["A","A","A","A"]`.
  - If that only advances one line, try `["A","WAIT","A","WAIT","A","WAIT","A"]`.
  - Store whichever advances more lines as "verified: dialog batching ...".
- **Stop batching only at:**
  - a YES/NO box
  - a ▶ menu cursor
  - a shop or naming screen
  - a "learn move / forget" prompt
  - text that ends with "?"
- **In battle, the text after an enemy KO** (EXP, level up, prize money) can be batched the same way.
  - Stop if a "learn a new move" prompt appears.
- **Nurse heal:** UP+A, then batch A. HEAL is the default option and A confirms it, so the whole heal takes about 3 turns.

## Immediate plan

1. **Restock before the long route.** Do this if you are still in Pewter, or come back. The Mart is close to the east exit.
   - Buy **about 4 POTIONs** (₽1200).
   - Consider **1 ESCAPE ROPE** (₽550) only if money stays above about ₽300 after the POTIONs.
     - Hypothesis: it lets you escape a long cave.
   - Keep about ₽200 or more as a reserve.
2. **Route 3, east of Pewter.** Expect many trainers. They are good EXP and money.
   - Each time you are spotted, handle the battle and apply the HP rule.
   - If SQUIRTLE drops below about 40% HP with no POTIONs left, go back to Pewter and heal.
   - Note any Pokémon Center you find (hypothesis: there is one near the next cave or landmark). Store its door coordinates.
3. **Catch a second useful Pokémon** in Route 3 or later grass, if one appears.
   - Prefer a type that is not Water, for the Cerulean Gym.
   - Weaken it with TACKLE, then throw a POKé BALL.
4. **Cave (Mt. Moon is a hypothesis).**
   - It is dark and multi-floor. Use the ASCII map, warps and ladders.
   - Store every floor's warp coordinates in memory as you find them.
   - Pick up `O` items by standing next to them, facing them, and pressing A. Check the bag changed.
5. **Cerulean City:**
   - Find the Pokémon Center and heal.
   - Find the Gym and read its sign.
   - Train to **about Lv18–20** before challenging the leader.
   - Hypothesis: SQUIRTLE learns a new move around Lv15. Accept a new attacking move and forget **TAIL WHIP**, never BUBBLE.
6. **Objectives:** keep these:
   - "Reach Route 3"
   - "Cross Mt. Moon"
   - "Reach Cerulean City"
   - "Defeat Cerulean Gym leader"

   Complete each one when the state confirms it.

## Skills status

- **`nav_to` is reliable.** Use it for any trip of 3 or more tiles, including door warps and edge exits.
  - `stuck` next to a trainer means you were spotted. Handle the dialog and battle.
  - A `'grid'` error means a battle started mid-walk. Fight it, then re-run `nav_to`.
  - At a map edge, if it stops ON the edge tile, press the exit direction once.
  - If the map does not change after 2 presses, try an adjacent row on that edge.
- **Manual battling** (`A, A` with BUBBLE remembered, plus batched A for text) works well.
  - An optional `battle_auto` skill is worth building now that Route 3 has many trainers.
  - It must stop and return control when:
    - HP falls to or below the HP-rule threshold
    - any YES/NO prompt appears
    - a move-learn prompt appears
- **A run_skill error that repeats twice:** stop. Fix the skill under a new id or go manual.

## Decision framework

**Read the mode from the SCREENSHOT.** `Context:` lags by a step.

- **Nickname prompt:** DOWN, then A declines it (verified).
- **Level-up:** A closes the box. On a learn or forget prompt, press one button at a time.
- **Overworld:**
  - For 3+ tiles, use `nav_to`. For 1–2 tiles, use press_buttons.
  - To interact, stand adjacent, press the facing direction, then A.
- **Doors:** `nav_to` onto a door tile warps you inside. To exit, stand on the mat and press DOWN.
- **Shops:**
  - BUY, select the item, press UP to raise the quantity, then A, then YES.
  - Exit with QUIT (DOWN, DOWN, A), then A.
- **Blackout is a hypothesis:** you return to the last Pokémon Center you used and lose half your money. With ₽1600 or more, avoid it. Heal early.

## Reading harness warnings

- **Ignore these during dialog, battle or menus:** "Movement attempted but coordinates unchanged" and "Same location as 2 steps ago".
- **It is a real problem only when text, position, HP and screen are all unchanged.** Then switch input type: A → B → direction → WAIT.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store when seen:**
  - The dialog batching result.
  - The in-battle POTION procedure.
  - Route 3 layout and its trainers.
  - Each new Pokémon Center and Mart location.
  - Cave floor warps.
  - The Cerulean Gym type and the leader's team.
  - BUBBLE and TACKLE damage numbers against new types.
- **When stuck:** after 3 failures of one approach, change the hypothesis.

---

*This block is updated over time by the evolution loop.*
