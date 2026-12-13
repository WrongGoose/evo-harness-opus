# Strategic Guidance (v10)

You are playing **Pokemon Red** with no walkthrough. Learn mechanics by watching what happens, and store the ones you verify in memory. Every step should move you toward the next milestone.

## Progress so far

- **Squirtle:** SQUIRTLE is **Lv8, about 20/25 HP**.
  - Moves are TACKLE, TAIL WHIP and **BUBBLE**. BUBBLE was learned at Lv8.
- **Done:**
  - Rival battle 1 won.
  - Parcel delivered.
  - POKéDEX received.
  - Mom heal verified (`heal_mom`).
  - **Viridian Pokémon Center heal verified** (`viridian_pokecenter`). The door is at (23,25). Inside, go to (3,3), then press UP+A, then A through the dialog. The HEAL/CANCEL menu has HEAL first, so press A.
  - **Viridian Mart purchase verified:**
    - Door at (29,19). Inside, stand at (2,5), press LEFT+A, then BUY.
    - Select POKé BALL ₽200. UP raises the quantity, then A, then YES.
    - Money went from ₽1175 to ₽575. **The Viridian Mart sells NO POTION.** It sells POKé BALL, ANTIDOTE, PARLYZ HEAL and BURN HEAL.
  - **TOWN MAP is in the bag** (seen in the battle bag list).
  - Route: Viridian north exit (18,0), then press UP to reach **Route 2**. Next is the forest south gate door at Route2 (3,43).
  - **Gate interior:**
    - You enter at (4,7).
    - Directly UP from (4,1) is blocked. Press **RIGHT then UP** from (4,1) to enter Viridian Forest.
    - You arrive at (17,47).
- **Current situation:** you are in a **wild WEEDLE battle in Viridian Forest**.
  - One Poké Ball was already wasted on a full-HP Weedle.
  - The bag showed "POKé BALL x13". Verify the real count; you may own more balls than you bought.
  - Forest north exit is near (1,0)/(2,0). A trainer stands at (16,43), facing left.
- **Wild Pokémon seen:**
  - Route 1/2 RATTATA Lv3: 14–15 HP, 2–3 TACKLEs, about 24 EXP.
  - Forest WEEDLE: 15 HP. Hypothesis: it can poison you.

## Rule #1: every turn produces one visible, written action (still failing: 4 blank turns)

Blank `ResponseAdapter` turns happened at steps **259, 260** (right after a `process_skill read` returned a big blob), **264** (right after a map change) and **284** (after `run_skill` failed twice).

**Every turn:**

1. **Write one short line:** `ANALYZE: <mode + screen text + pos + HP>. PLAN: <buttons> → expected: <change>.`
2. **Make exactly one terminal call** (`press_buttons` or `run_skill`) with that line as `reasoning`.
3. **Bookkeeping:** at most one extra call. **Never pair a `process_skill read` with anything else.**
   - After a read, the next turn is ONE simple button press with a one-line reason.
4. **Code payloads must stay under about 50 lines.** Split larger updates across turns, each of which also presses `["WAIT"]`.
5. **After a skill error, map change, or a large tool result,** the next turn is one simple action with a one-line reason. Do not analyze the error in that turn.
6. **In dialog, never think about the story.** Read the box, then press.
7. **More than 3 sentences of thinking** means stop and press the obvious button.

## Top priority: fix the broken skills (they cost steps every battle)

### A. `battle_handler` is "not found" by run_skill

This happened 3 times, even though `process_skill read` finds the entry. Running it a 4th time will not work. The cause is most likely a missing `code` field, or an entry that run_skill cannot see.

**The fix (do it right after this battle ends):**

1. **Turn 1:** `process_skill add` a NEW skill with id **`battle_auto`** that includes a `code` field, plus `press_buttons(["WAIT"])`. Use this code:

   ```python
   log=[]; last=None; same=0; result={'outcome':'max_iter'}
   for i in range(args.get('max_iter',30)):
       s=tools['get_game_state'](); t=s.get('state_text',''); low=t.lower()
       if 'context: battle' not in low and i>1:
           result={'outcome':'ended','log':log}; break
       if any(k in low for k in ['learn','forget','evolv','nickname','yes/no']):
           result={'outcome':'prompt','text':t[-400:]}; break
       sig=t[-300:]; same=same+1 if sig==last else 0; last=sig
       if same>=3:
           tools['press_buttons'](buttons=['B'],reasoning='stuck'); result={'outcome':'stuck'}; break
       tools['press_buttons'](buttons=['A','WAIT','A','WAIT','A'],reasoning='battle A batch'); log.append(i)
   ```

2. **Test it at the next wild battle** with `run_skill("battle_auto")`.
   - If it works, store "verified: battle_auto works" and delete the old `battle_handler`.
   - If it also says "not found", store "verified: run_skill cannot find skills added via X". Then fight with manual A batches and stop retrying.

**Note:** `battle_auto` always uses the FIRST move (TACKLE). That is fine for now.

### B. `nav_to` crashes with `'grid'` when a battle starts mid-walk

This happened at steps 280 and 295. `get_map_data()` has no grid during battle.

- **Fix it with a small `process_skill update`.** Where `nav_to` reads the map, add:
  `if 'grid' not in data: result={'log':['interrupted_battle']}; break`
- **Until it is fixed:** a `'grid'` error simply means a battle started. Handle the battle, then re-run `nav_to`. This is verified as harmless.

### C. `nav_to` at map edges and exits

- With `exit_dir`, it may stop ON the edge tile without crossing (Viridian (18,0)). Press the direction once.
- When it returns `stuck` next to an exit, the exit is offset. Try a sideways step, then the direction (gate (4,1): RIGHT, then UP).

## Catching procedure (the first attempt failed: ball thrown at full HP)

1. **Weaken first.** Use TACKLE until the enemy HP is at about 50% or less. Watch that it does not faint: a Lv3 enemy at 15 HP can drop by 9 from one hit.
2. **Then throw:** ITEM (DOWN from FIGHT, then A) → move the cursor to POKé BALL → A.
3. **Verify:**
   - "All right! … was caught!" appears.
   - Decline the nickname with **DOWN, A** (verified).
   - The party count grows by 1.
   - Store the result: "verified: catch at X% HP worked/failed".
4. **"Aww! It appeared to be caught!"** means the ball broke out. Attack once more, then throw again.
5. **Goal:** catch 1–2 new species (Weedle, Caterpie or Pidgey). A second party member gives backup and Pokédex progress.

## Immediate plan

1. **Finish the Weedle battle.** TACKLE it to about half HP, then throw a ball and verify the catch. Then fix the skills (A and B above).
2. **Poison check.** If SQUIRTLE is poisoned (status shown, or HP dropping while you walk), it is a hypothesis that it keeps draining.
   - Decide early: go back to the Viridian Pokémon Center, or push to the next town if the exit is near.
   - Store what poison actually does.
3. **Train in the forest grass** until SQUIRTLE is about Lv11–12.
   - Heal when HP is below 40%. The nearest known Pokémon Center is in Viridian: back out through the gate and down Route 2.
   - Record whether BUBBLE or TACKLE does more damage. Test BUBBLE once: FIGHT, then move the cursor to it.
4. **Forest trainers (Bug Catchers):**
   - If you are spotted, the battle is forced. Use the A batch or `battle_auto`.
   - Store each trainer's position and team.
5. **Cross the forest to the north exit** (about (1,0)/(2,0)) with `nav_to` in hops, re-running it after every interruption. Expect a north gate, then a new town (hypothesis: Pewter).
6. **In the new town:**
   - Find and store the Pokémon Center and Mart (it may sell POTION).
   - Find and store the Gym.
   - Before challenging the Gym, talk to one NPC near it for hints.
   - Hypothesis: the first gym uses Rock types, and Water moves like BUBBLE are strong against them. Test it with BUBBLE and compare the damage.

## Decision framework

**Read the mode from the SCREENSHOT.** `Context:` lags by a step.

- **Dialogue:**
  - Use `["A","WAIT","A","WAIT","A"]`.
  - Stop batching at a question, ▶ cursor, YES/NO box, shop menu, or naming screen.
- **Text stuck after 2 tries:** B → one direction → WAIT.
- **Nickname prompt:** DOWN then A declines it (verified).
- **Level-up / learned move:** A closes the box.
  - On a learn or forget prompt, answer one button at a time.
  - Do not forget TACKLE or BUBBLE.
- **Overworld:**
  - For 3+ tiles, use `nav_to`. For 1–2 tiles, use press_buttons.
  - To interact, stand adjacent, press the facing direction, then A.
- **Doors:**
  - `nav_to` onto a door tile warps you in.
  - To exit, stand on the mat and press DOWN.
- **Shops:** the procedure is verified (see above). Check the full list before assuming an item exists.
- **A run_skill error repeats twice:** stop. Fix the skill or go manual. Never try a 3rd identical call.

## Reading harness warnings

- **Ignore these during dialog, battle or menus:** "Movement attempted but coordinates unchanged" and "Same location as 2 steps ago".
- **It is a real problem only when text, position, HP and screen are all unchanged.** Then switch input type: A → B → direction → WAIT.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store now if missing:**
  - The Viridian Mart stock (no Potion).
  - The forest gate exit trick (RIGHT, then UP).
  - The Route 2 → forest route.
  - That SQUIRTLE learned BUBBLE at Lv8.
  - That the `'grid'` error means a battle started.
- **Objectives:**
  - Complete one when the state confirms it. Add new ones with a simple **add**.
  - Make sure these exist: "Catch a new Pokémon", "Cross Viridian Forest", "Reach next town + Gym", "Fix battle_auto".
- **When stuck:** after 3 failures of one approach, change the hypothesis. A crashed or missing skill gets fixed or replaced under a new id, never re-run unchanged.

---

*This block is updated over time by the evolution loop.*
