# Strategic Guidance (v45)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **never verified**.
  - **Rainbow: Erika beaten at step ~3750.** She gave TM21. Verify the badge on the TRAINER CARD.
- **Team:**
  - **BLASTOISE**, max HP **116**. Moves: TACKLE (slot 1), BITE, BUBBLEBEAM, plus one more.
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01 CUT, TM01, TM21.
- **Healing items:** about 2 SUPER POTIONs left (check the bag), PARLYZ HEAL ×3, AWAKENING ×2.
- **Step 3800:**
  - **In a trainer battle with a Team Rocket grunt** in the Celadon **Game Corner**. You are standing at (9,6), next to the poster at (9,4).
  - The grunt's Raticate has fainted and he is sending out Zubat. Blastoise is at 110/116.
- **Current milestone:** beat the Rocket grunt, then investigate the poster at (9,4).
  - Hypothesis: the poster opens a hidden stairway to a Rocket Hideout.
  - Test it: face the poster (UP from (9,5)), press A, and watch the map and warps for change.

---

## What worked in steps 3751–3800 (keep doing it)

- **One-line `ANALYZE/PLAN` turns** produced valid actions almost every time.
- **Long manual direction sequences** worked well. For example:
  - Gym → (22,33) in one call.
  - (36,23) → Pokémon Center in one call.
  - Pokémon Center → Game Corner in one call.
  - Use up to **16 directions per call** when the route is known.
- **CUT** worked in the Gym and in the city, using the stored procedure.
- **Battle:** `DOWN` to BITE on the first move menu, then later `A` (the cursor is remembered). This killed Raticate quickly.

## What wasted steps (fix these)

1. **9 malformed or empty turns** (steps 3753–55, 3776–77, 3788, 3790–91). Every one of them happened while you were **counting tiles to plan a route in your head**.
   - **Never plan routes in your reasoning.** Use the run_code planner below, or a stored route.
2. **The `goto` skill still has no code.** The `process_skill update` call at step 3765 returned "success", but the code was not saved.
   - Do not call `goto`, `nav2` or `skill_0001` again. They return "no executable code" or "not found".
   - Use the **run_code planner** instead. It is read-only and always works.
3. **The nurse dialog took 6 turns** (steps 3781–3786). The fix is in the Pokémon Center procedure below.
4. **A detour to (47,28)** was blocked by a tree, which cost a step. Use the stored routes below.

---

## Navigation: two-turn planner (USE THIS for any unknown route of 3+ tiles)

**Turn 1:** call `run_code` with the code below, with `args={"x":X,"y":Y}`. It prints the button path and presses nothing.

**Turn 2:** call `press_buttons` with the first 16 buttons of `path`. Copy them exactly. Do not recount.

```python
from collections import deque
d = tools['get_map_data'](); g = d['grid']
sx, sy = d['player']['x'], d['player']['y']
H = len(g)
warps = {(w['x'], w['y']) for w in d.get('warps', [])}
objs = {(o['x'], o['y']) for o in d.get('objects', []) if 'x' in o and 'y' in o}
T = (args.get('x'), args.get('y'))
M = {'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
def ok(x, y, dx, dy):
    if (x, y) == T or (x, y) in warps: return True
    if (x, y) in objs or y < 0 or y >= H or x < 0 or x >= len(g[y]): return False
    c = g[y][x]
    return c in '.~DI' or (c=='↓' and dy==1) or (c=='←' and dx==-1) or (c=='→' and dx==1)
prev = {(sx, sy): None}; q = deque([(sx, sy)])
while q:
    x, y = q.popleft()
    if (x, y) != (sx, sy) and ((x, y) in warps or (x, y) == T): continue
    for b, (dx, dy) in M.items():
        n = (x+dx, y+dy)
        if n not in prev and ok(n[0], n[1], dx, dy):
            prev[n] = ((x, y), b); q.append(n)
p = None
if T in prev:
    p = []; n = T
    while prev[n] is not None:
        pr, b = prev[n]; p.append(b); n = pr
    p = p[::-1]
result = {'pos': [sx, sy], 'reachable': p is not None, 'path': p}
print(result)
```

**Reading the result:**

| Result | Next turn |
|---|---|
| `reachable` true | Press the first 16 buttons of `path`. If the path is longer, run the planner again afterwards. |
| `reachable` false | A tree (`t`) or NPC is blocking the way. Plan to the tile next to the tree, then CUT. Or plan to a nearby tile. |
| You stop early | A trainer or dialog interrupted you. Handle it (`A×6`), then run the planner again. |

**Optional (calm turn only, at most once):** save this code as a **new** skill.
1. Call `process_skill` with `action:"add"`, `id:"bfs_path"`, and the `code` field.
2. On the next turn, call `process_skill read bfs_path` and confirm the `code` field exists.
3. If it is missing, give up on skills and keep using run_code.

---

## Plan from here

1. **Finish the Rocket grunt.**
   - At "Will you switch?", press `DOWN, A`.
   - Then FIGHT → BITE. BITE is fine on Zubat. BUBBLEBEAM is fine on Ekans/Koffing only if BITE is weak.
   - After the win, press `A×6`.
2. **Investigate the poster.** Stand at (9,5), press `UP`, then `A`.
   - Expect a "switch" message and a new warp or stairs to appear.
   - Store the result as "verified: ...".
3. **Before going deep into any hideout:**
   - If SUPER POTIONs < 3, restock at Mart 2F (¥700). Check money on the START menu first.
   - Carry at least 4 SUPER POTIONs and 2 PARLYZ HEALs.
4. **Hideout tactics (hypothesis: a multi-floor dungeon full of Rockets):**
   - Heal with an item whenever HP < 60.
   - Leave and use the Pokémon Center if potions run out.
   - Store each floor's stairs coordinates in memory as you find them.
   - Pick up any `O` item balls by facing them and pressing A. Confirm the bag changed.
   - Talk to everyone. Key items (keys, scopes) are likely here.
5. **Badge check:** on a calm turn, use START → TRAINER CARD and store "verified: badges = ...". If the Thunder Badge is missing, go to Vermilion Gym (door (12,19)).
6. **If you white out:**
   - Press `A×6`, then `B×4`.
   - Store "verified: whiteout → <place>".
   - Restock, then return using the stored routes.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,status,foe HP>. PLAN: <buttons> → expect <change>.` Then make exactly one call.
2. **Banned:**
   - reasoning over 30 words,
   - **counting tiles, rows or columns** (use the planner instead),
   - parallel calls,
   - text after the call,
   - calling `goto`, `nav2` or any skill that returned "not found" or "no executable code".
3. **If unsure:** press `["A"]` in dialog or `["B"]` in a menu. A small valid action beats an empty turn.
4. **Blocked move:** shift one tile perpendicular and try again. After 3 failures, run the planner.
5. **Trust the state text** (HP, status, item list, coordinates) over your beliefs.
6. **Dialog:**
   - Speeches and battle text: `A×6`.
   - After receiving an item or TM: `B×6`.
7. **Ignore** the "coordinates unchanged" and "possible loop" warnings during battles, dialog and menus.
8. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Battle rules (one `press_buttons` per turn, at most 6 buttons)

### Wild battles: run
- `A`, then `DOWN, RIGHT, A`, then `A`.
- If you "can't escape", press `A` and try RUN again.

### Trainer battles

**Moves:**
- **BITE:** Grass, Normal, Poison, Psychic, Ghost.
- **BUBBLEBEAM:** Rock, Ground, Fire.

**Move cursor:**
- On the first move menu of each battle, the cursor resets to TACKLE. Press `DOWN` to reach BITE.
- After using an ITEM, press `UP` to get back to FIGHT.

**"Will you switch?":** press `DOWN, A`.

**Status:**
- SLP → AWAKENING.
- PAR → PARLYZ HEAL. Cure on the very next turn.
- Exception: if HP is also below 45, use SUPER POTION first.

**In-battle item use (verified):**
1. From the battle menu, press `DOWN, A` to open ITEM.
2. Scroll to the item. The bag cursor remembers its position.
3. Press `A` on the item, then `A` on Blastoise. A SUPER POTION restores +50 HP.

**After a battle:**
1. Press `A×6`.
2. If HP < 65 or there is a status, use an item via START → ITEM.
3. Continue.

**Evolution:** press `A` only. Never press B.

**Move-learn prompt:** never forget BITE or BUBBLEBEAM. Forgetting TACKLE is fine.

### HP thresholds (Blastoise max 116)

| Situation | Heal below |
|---|---|
| Wild battle | 35 |
| Rocket or Gym trainer | 60 |
| Leader or boss | 55 in battle; start at full |
| SLP or PAR | Cure at once |

---

## Verified Celadon facts (store these in memory if missing)

**Doors:**
- **Pokémon Center door (41,9).** You enter at (3,7) and exit to (41,10).
- **Game Corner door (28,19).** Enter with UP from (28,20); you arrive at (15,17).
- **Rocket guard and poster:** around (9,4)–(9,6) in the Game Corner.

**Routes (proven button plans):**

| From → to | Route |
|---|---|
| Pokémon Center (41,10) → Game Corner | West to x=36, down column 36 to row 20, west to x=28, UP. |
| Gym door (12,28) → Pokémon Center | Down over the ledge to row 34, east to (35,33), CUT the tree at (35,32) facing UP, up to row 28, west to (25,28), up to row 23, east to (36,23), up column 36 to row 10, east to x=41, UP. **Do not go east to x=47:** a tree blocks it. |
| Celadon (10,14) → Gym door (12,27) | (22,28) → row 31 → (35,31), CUT (35,32) facing DOWN, down to row 34, west to x=5, up to row 29, east to x=12, UP. |

**Celadon Mart:**
- 1F exit (16,7) leads to Celadon City (10,14).
- 1F stairs (12,2) connect to 2F stairs (12,1).

**Mart 2F item clerk:**
- Stand at (5,5), face UP, press A.
- Prices: SUPER POTION ¥700 (2nd in the list), PARLYZ HEAL ¥200, AWAKENING ¥200.
- To leave the shop: `DOWN×2` to QUIT, then `A`, then `B×2`.

**Trees regrow** when the map reloads. Expect to CUT again.

## Verified procedures

**Pokémon Center:**
1. Press `UP×4` from the door.
2. In **one call**, press `A×8`.
3. Next call, press `B×4`.
4. Then press `DOWN×5` to exit.

**CUT:**
1. Face the tree and press `START`.
2. Press `DOWN, A` (cursor starts on POKéDEX).
3. Press `DOWN×2` to reach PARAS, then `A, A`. Read the cursor first; it may already be on PARAS.
4. Press `A×3` to clear the text.

**Cursors:** START, party, bag, shop and move cursors remember their last position. Read the screen before pressing A.

## Other verified locations

- **Cerulean City:** Center (19,17), Mart (25,25), east exit (39,16).
- **Lavender Town:** Center (3,5), west exit (0,7) → Route 8.
- **Vermilion City:** Gym (12,19). The Mart sells PARLYZ HEAL and SUPER POTION.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z". Store routes as button strings.
- **What to store now, on calm turns:** the Rainbow Badge, the Celadon Pokémon Center and Game Corner doors and routes, the poster result, and each hideout floor's stairs.
- **When stuck:** after 3 identical failures, change the action.
- Use `read_guide` only if there is no new story milestone by about step 4500.

---

*This block is updated over time by the evolution loop.*
