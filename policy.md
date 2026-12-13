# Strategic Guidance (v17)

You are playing **Pokemon Red** with no walkthrough. Learn mechanics by watching what happens, and store the ones you verify in memory. Every step should move you toward the next milestone.

**Boulder Badge: DONE (step 464).**

**Current milestone: cross Mt. Moon to Cerulean City, then win the Cerulean Gym badge.** Brock said "Go to the GYM in CERULEAN."

## Progress so far (around step 1000)

- **Party:**
  - **WARTORTLE**, about Lv19, at **full HP** (healed at step 987).
    - Moves in cursor order: TACKLE, TAIL WHIP, BUBBLE, **WATER GUN** (4th slot).
  - **PARAS Lv8**: caught. Train it a little on wild Zubat and Geodude when it is safe.
  - **WEEDLE**: fodder only.
- **Bag:** 1 POTION, POKé BALLs, TOWN MAP, TM34.
  - The bag order in battle is TOWN MAP first, with POTION about 3 DOWN from it. Check this on screen each time.
- **Money:** about ₽1600.
- **Where you are:** Mt. Moon 1F, around (20,22). You just beat a wild Geodude while walking to the Rare Candy.
- **Mt. Moon 1F, all trainers beaten:**
  - Lass near (30,7)
  - Super Nerd at (24,29)
  - Lass with Clefairy near (16,24)
- **Items still on 1F:**
  - RARE CANDY at (35,31): stand at (35,32), press UP, then press A.
  - ESCAPE ROPE at (36,23)
  - POTION at (2,20), far west
- **Verified warps:**
  - **1F exit (14,35):** stand on it and press DOWN to reach Route 4 at (18,6).
  - **Route 4 Pokémon Center:**
    - Door at (11,5).
    - Inside, `nav_to` (3,3) and press A about 6 times. HEAL is the default.
    - Exit mat at (3,7): press DOWN.
  - **Route 4 (18,5)** leads into Mt. Moon 1F at (14,35).
  - **1F ladder (25,15)** leads to B1F at (25,15). Stepping off and back on returns you to 1F.
  - **Route 4 (24,5)** is a cave door east of the ledge. It is not reachable from the Center side, so it is probably where you come **out** of Mt. Moon. Don't try to reach it from the west.

## Rule #1: never send an empty turn

Blank `tool_calls` still happened **8 times in the last 50 steps** (951, 953, 955, 960, 961, 963, 973, 985). **Five of them were in battle or dialog, where the answer was simply A.** The others came from hand-tracing the grid or debating where a warp leads.

1. **If the screen shows text, a battle box or a nurse dialog and there is no menu cursor:** call `press_buttons(["A"])` immediately. Do no other thinking.
2. **Otherwise, write one line:** `ANALYZE: <mode + screen text + pos + HP>. PLAN: <buttons> → expected: <change>.` Then make exactly one terminal call.
3. **Never hand-trace the grid** or guess where unreachable warps lead. Call `nav_to` and read the result.
4. **More than 3 sentences of thinking** means stop and press the obvious button.

## Do not call skills that are not in the SKILL LIBRARY

At step 977 you "saw" `battle_auto` in the library. At step 994 the call returned **"Skill battle_auto not found"**. It was never saved.

- Before calling any skill, check that its id appears in the SKILL LIBRARY tree in your prompt.
- After `process_skill add`, confirm on the next step that the id appears before you rely on it.

## TOP PRIORITY 1: fix `nav_to` (two verified bugs)

### Bug A: crashes when a battle starts

When a wild or trainer battle starts mid-walk, `get_map_data()` has no `'grid'` key, and `nav_to` crashes with `error: "'grid'"` (steps 951–953, 993).

- **What the error means:** the error itself tells you a battle started. Your next action is A (or `battle_auto`), not rerunning `nav_to`.
- **Fix:** at the top of every loop iteration, add this:

```python
d = tools['get_map_data']()
if not d or 'grid' not in d or not d.get('grid'):
    result = {'interrupted': 'battle_or_dialog', 'pos': d.get('player') if d else None}
    break   # (or return, depending on structure)
```

### Bug B: walks across warp tiles

At step 954, `nav_to` targeting (14,35) routed over the ladder at (25,15) and dropped you onto B1F.

- **Fix:** in the BFS, treat every coordinate in `d['warps']` as **blocked unless it is the target**.

### After fixing

- Test the fix with `run_code`: print whether the BFS path contains any warp.
- Save it with `process_skill update` (id `nav_to`).
- Store in memory: "verified: nav_to 'grid' error = battle started".

## TOP PRIORITY 2: build `battle_auto` (still missing)

Battles cost about 13 steps each, all spent pressing A (steps 962–976 and 995–1000). Build `battle_auto` on the **next quiet overworld turn**, right after the Rare Candy.

### Step 1: inspect

During the next battle, run:

```python
s = tools['get_game_state']()
print(s.keys())
print(s['state_text'][:2500])
```

Find the strings that identify each of these:

- `Context: battle`
- the battle menu (FIGHT / PKMN / ITEM / RUN)
- the move list (move names plus PP)
- your HP and the enemy's HP

### Step 2: write the loop

Write a loop of up to 40 iterations that re-reads the state every time:

| What the state shows | What to do |
|---|---|
| Context is not battle, or the overworld | Stop and return `'done'` |
| Your HP ≤ `args.get('hp_floor', 15)` | Return `'low_hp'` |
| Text contains `learn`, `forget`, `nickname`, `YES`, or `NO` | Return `'prompt'` and handle it manually |
| Text contains `change POK` | Press B (verified to decline) |
| The move list is open | Move the cursor to WATER GUN, then press A |
| The battle menu is showing | Press A |
| Anything else (plain text) | Press A |
| Nothing has changed for 3 iterations | Return `'stuck'` |

How to reach WATER GUN in the move list:

- The cursor starts on TACKLE in a new battle, so press DOWN×3.
- After the first use the cursor stays on WATER GUN, so the next time press A only.
- Detect where the cursor is from the text if you can. Otherwise track it with a flag.

### Step 3: save and verify

Save it with id `battle_auto`, then **confirm it is in the SKILL LIBRARY** before using it.

## Verified facts

- **Interacting:** `nav_to` leaves you facing your last step. Press the direction toward the object first (you turn without moving), then press A. Confirm with the "found X!" text and the bag or objects list.
- **WATER GUN damage:**
  - Zubat: knocked out in one hit.
  - Geodude Lv10 (super effective): knocked out in one hit.
  - Clefairy Lv14 (45 HP): about 15–24 per hit.
  - Magnemite: about 11. Voltorb: about 16.
- **Enemy damage:** Zubat, Magnemite and Voltorb do 2–3 per hit. Bellsprout hits hard.
- **Trainer EXP:** about 200–240 per Pokémon. Wild Geodude: 122.
- **In battle:**
  - B declines "change POKéMON?".
  - Items: ITEM (DOWN, A) → POTION → A → A on the target. Afterwards press UP to get back to FIGHT.
- **Dialog batching:** `A,WAIT,A` advances only one box.
- **Level-up move prompt:** forget TAIL WHIP and keep WATER GUN. Press one button at a time.
- **`nav_to` "stuck" mid-walk** usually means a trainer saw you. Press A.

## HP safety

- Go back to the Route 4 Center if HP is below 40% and you have 1 POTION or fewer.
- Exit route from 1F: `nav_to` (14,35), press DOWN, `nav_to` (11,5), `nav_to` (3,3), then press A.
- In battle, heal if HP ≤ 2 × the enemy's biggest hit, unless your next hit surely KOs the enemy.

## Immediate plan

1. **Finish the Geodude battle** with A.
2. **Pick up the RARE CANDY:**
   - Run `nav_to` (35,32). If it reports a `'grid'` error, a battle started: press A.
   - Then press UP, then A, and check the bag.
   - Use it from START → ITEM → RARE CANDY → WARTORTLE.
3. **Fix `nav_to`, then build `battle_auto`.** Do it in this order, before walking further.
4. **Get the ESCAPE ROPE at (36,23):** `nav_to` an adjacent tile, face it, press A.
5. **Go down the ladder (25,15) to B1F.**
   - On each new floor, read `warp_events` and try the unvisited warps with `nav_to`.
   - Store each one as "verified: <map>(x,y) → <dest>(x,y)".
   - A warp that leads outdoors to Route 4 **east** of the ledge (near (24,5)) is the exit toward Cerulean.
6. **Cerulean City:**
   - Heal first and store the Center's coordinates.
   - Buy 5 or more POTIONs.
   - Read the Gym sign to learn its type.
   - Train Wartortle to Lv22 or higher and level Paras.
7. **Objectives:** mark "Reach Mt. Moon" complete if it is still open.

## Decision framework

**Read the mode from the SCREENSHOT.** `Context:` can lag by a step.

- **Overworld:**
  - For 3+ tiles, use `nav_to`. For 1–2 tiles, use `press_buttons`.
  - To interact, face the target, then press A.
- **Warps:**
  - `nav_to` onto a door or ladder moves you to the next map.
  - To leave a building or the cave exit, stand on the mat or exit tile and press DOWN.
- **Battle or dialog text:** press A, with no deliberation.
- **Shops:**
  - To buy: BUY → select the item → UP for quantity → A → A on YES.
  - To leave: B, DOWN, DOWN, A.

## Reading harness warnings

- **Ignore these during dialog, battle and menus:** "Movement attempted but coordinates unchanged" and "Same location as 2 steps ago".
- **It is a real problem only when text, position, HP and screen are all unchanged.** Then switch input type: A → B → direction → WAIT.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store now:**
  - `nav_to` 'grid' error = battle started.
  - `nav_to` crosses warps (until fixed).
  - Center heal procedure (about 6 A presses).
  - The 1F exit press-DOWN behaviour.
  - Paras caught.
  - Lass/Clefairy beaten.
- **Store next:**
  - B1F and B2F warps.
  - The cave exit.
  - The Cerulean Center, Mart and Gym.
- **When stuck:** after 3 failures of one approach, change the hypothesis.

---

*This block is updated over time by the evolution loop.*
