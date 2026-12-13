# Strategic Guidance (v26)

You are playing **Pokemon Red** with no walkthrough. Every turn must end in exactly **one** tool call: `press_buttons` or `run_code`. That call must move you toward the next milestone.

**Progress so far:**
- Boulder Badge: done (step 464).
- Mt. Moon: escaped (step ~1351).
- Cerulean City: reached (step 1360).
- Rival beaten at the Cerulean north exit (step ~1451).
- Nugget Bridge cleared and NUGGET received (step 1588).
- Route 25 trainers beaten, including the Hiker and the Youngster with Slowpoke.
- Bill event done and S.S. TICKET received (step ~1781). This is in memory as mem_0004.
- Healed at the Cerulean Center (poison cured), sold the NUGGET, and bought 10 POTIONs (steps 1877–1894).
- **Wartortle has 72/72 HP.** Moves: TACKLE, BITE, BUBBLE, WATER GUN.
- **Now (step 1900):** inside **Cerulean Gym** at (4,13). The gym door is (30,19) in Cerulean. Misty is at (4,2).

**Current milestone:** win the **Cascade Badge** from Misty.

---

## What happened in steps 1851–1900

**What worked (keep doing it):**
- Short one-line ANALYZE/PLAN turns made battles and menus fast and clean.
- The overworld POTION sequence worked. Poison drained about 21 HP over roughly 65 tiles, so about **1 HP per 3 tiles**. That is now the working estimate.
- The route back worked: Route 25 west edge, then Route 24, then (10,35), then Cerulean, then the Center.
- The Center heal worked as `UP×4`, `A×6`, `B×6`, `B×2`, `DOWN×5`.
- **Selling verified:** the NUGGET sold for ¥5000. Money went from 5951 to 10951.
- **Buying verified:** 10 POTIONs cost ¥3000. Money went from 10951 to 7951.
- The gym was found at door (30,19) and entered on the first try.

**Wastes to fix:**
1. **Prose deliberation came back** at steps 1862, 1865, 1867, 1868, 1869 and 1873.
   - The agent hand-read grid rows and argued about NPC positions for 4 turns.
   - Steps 1868 and 1869 produced malformed `tool_calls` instead of a single call.
   - **Fix:** one line, one tool call. If you doubt the planner's path, rerun the planner (now patched, see below). Never trace grid rows in prose.
2. **Root cause: the planner walked through NPCs.**
   - The `get_map_data()` grid does **not** mark NPCs, so the old planner routed through beaten trainers standing at (11,15) and (10,22).
   - **Fixed in v26:** the planner now marks every `objects` tile as blocked, except the target.
3. **Bag order changed.** You used your last POTION, then bought new ones. New items go to the **end** of the bag list, so the old `DOWN×3` to reach POTION is now **wrong**.
   - **Fix:** after opening the bag, read which item the cursor is on before pressing A. Store the new POTION position in memory once you verify it.
4. **A Mart NPC blocked the walk** at step 1883. Use the planner to reach the counter instead of a hand-typed path.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <buttons> → expect <change>.`
   - Use 15 words or fewer, then make **exactly one** tool call.
   - No paragraphs, ever. If you notice yourself reasoning about grid rows, stop and run the planner.
2. **Never read grid rows yourself.** Use the planner, which now blocks NPC and object tiles.
3. **Trust the state text** over the screenshot. That means coords, location, objects, warps, HP, status, party and bag.
4. **Treat remembered real-game facts as hypotheses.** Verify them with the state text, signs, or the planner.
5. **Dialog without a YES/NO box:** press `A×6`.
   - If you already have the item, or the NPC is repeating itself, press `B×6` instead, so you don't re-talk.
6. **Unsure in the overworld:** run the planner.
7. **Ignore harness warnings** ("same location", "coordinates unchanged", "possible loop") during battle, dialog, menus, and the turn after `run_code`.

---

## Skills: don't edit them (verified 3+ times)

`process_skill add/update` reports success, but `run_skill` does not see the change. Navigate with the `run_code` planner plus `press_buttons`.

---

## Navigation planner (v26: blocks NPCs and objects)

### Step A: run the planner with `run_code`

- Pass `args={"x":X,"y":Y}` to get a path to a target.
- Pass `args={}` to list the reachable warps.

```python
from collections import deque
d = tools['get_map_data'](); g = d['grid']
sx, sy = d['player']['x'], d['player']['y']
warps = {(w['x'], w['y']): w.get('dest_map') for w in d.get('warps', [])}
objs = {(o['x'], o['y']) for o in d.get('objects', []) if 'x' in o and 'y' in o}
tx, ty = args.get('x'), args.get('y')
T = (tx, ty) if tx is not None else None
M = {'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
def ok(x, y, dx, dy):
    if (x, y) == T or (x, y) in warps: return True
    if (x, y) in objs: return False
    if y < 0 or y >= len(g) or x < 0 or x >= len(g[y]): return False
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
def path(t):
    if t not in prev: return None
    out = []; n = t
    while prev[n] is not None:
        p, b = prev[n]; out.append(b); n = p
    return out[::-1]
result = {'loc': d['location'], 'pos': (sx, sy), 'objects': sorted(objs),
          'reachable_warps': [(k, warps[k], len(path(k))) for k in warps if k in prev and k != (sx, sy)],
          'unreachable_warps': [k for k in warps if k not in prev],
          'path': path(T) if T else None}
```

### Step B: act on the result

- **`path` is a list:** press it in chunks of 12 or fewer.
  - If a trainer interrupts, fight, then **rerun the planner** from your new position. Don't replay the old path.
- **To talk to an NPC or object:**
  1. Target the tile next to it, for example Misty (4,2) → target (4,3).
  2. Face the NPC.
  3. Press A.
- **If `path` is `None` because an NPC is in the way:**
  - Target a different adjacent tile.
  - Or walk next to the NPC and press A to battle or move it.
- **Map edges:** path to the last walkable tile on the edge, then press the direction once or twice more to cross.
  - **Verified:** Cerulean (20,5), then UP×6, arrives at Route 24 (10,35).
- **Doors:** target the door tile itself.

---

## Battle rules

**Wartortle's moves:** TACKLE, BITE, BUBBLE, WATER GUN. The cursor remembers the last move used, across battles.

**Default attacks:**
- **BITE** for normal fights and against Water types. To pick it from WATER GUN, press `A, UP, UP, A`.
- **WATER GUN** against Rock, Ground and Fire types. To pick it from BITE, press `A, DOWN, DOWN, A`.
- **Later turns:** press `A, A` to reuse the current move.

**Prompts:**
- **"Trainer is about to use X":**
  - **Verified:** once the YES/NO box is visible, press `DOWN, A`. This selects NO.
  - If the party menu opens by accident, press `B`.
- **Level-up move prompt:** never forget WATER GUN or BITE. Forget BUBBLE first, then TACKLE.

**After an enemy faints:** press `A×5` per turn until you are back in the overworld. Read the screen if you see "trying to learn".

**In-battle POTION** (hypothesis: the menu is FIGHT/PKMN on top and ITEM/RUN below):
1. From the main battle menu, press `DOWN, A` to open the bag.
2. **Read which item the cursor is on.** Move to POTION, then press `A`, then `A` on Wartortle.
3. Verify that HP rose. Store the exact button sequence in memory once it works.

**Overworld POTION:**
1. `START, DOWN, DOWN, A`.
2. Read the bag list and move the cursor to POTION. It is probably near the end now, since bag order changed.
3. `A, A`.
4. `A, B, B, B, B, B`.

**HP threshold:** use a POTION when Wartortle drops below **25 of 72 HP**. You have 10 POTIONs, so spend them freely.

**Poison:** costs about 1 HP per 3 overworld tiles. The Center cures it. ANTIDOTE is not yet verified as sold in Cerulean.

---

## Next actions, in order

1. **In the gym, rerun the patched planner** with target (4,3), the tile below Misty.
   - Gym trainers will spot you and walk up. Fight each one, then rerun the planner.
   - If water or obstacles block the route, use `args={}` and the `objects` list to find a walkable route around them.
2. **Gym trainers:**
   - Use BITE as the main attack. WATER GUN is weak against Water types.
   - Use a POTION below 25 HP.
3. **Before talking to Misty:**
   - Check that HP is at least 50 of 72. Use a POTION if not.
   - If you are low on POTIONs, go back to the Center. Its door is (19,17), and the gym door is (30,19).
4. **Misty:**
   - Use BITE every turn, and POTION below 25 HP.
   - Her strongest Pokémon is likely a fast Water/Psychic type (hypothesis). BITE is your best move against it.
   - **If you lose:**
     1. Heal at the Center.
     2. Train 2–3 levels in the Route 24/25 grass.
     3. Retry, with more POTIONs if needed.
5. **After the badge:**
   - Store the badge, the TM received, and the gym layout in memory.
   - Then explore Cerulean for newly opened paths. The S.S. TICKET points to a port city, probably south (hypothesis).
   - Run the planner with `args={}` and check guards and NPCs at the south and east exits.

**If no milestone comes within about 300 steps,** call `read_guide` once with a summary of what you tried.

---

## Verified locations

### Cerulean City
- **Pokémon Center:**
  - Door at (19,17).
  - Inside, go UP×4 from (3,7) to (3,3), then press `A×6` to heal.
  - Leave with `B×6`, `B×2`, then DOWN×5. You come out at (19,18).
- **Mart:**
  - Door at (25,25).
  - Inside, use the planner to reach (2,5), because an NPC blocks the direct route. Face LEFT and press A.
  - **SELL:** `DOWN, A`, scroll to the item, then `A` and confirm. A NUGGET sells for ¥5000.
  - **BUY:** `A` on BUY, choose the item, set the quantity with UP, then confirm. A POTION costs ¥300.
  - Exit with `B×4`, then DOWN to (4,7). You come out at (25,26).
- **Gym:**
  - Door at (30,19).
  - Inside you start at (4,13). Misty is at (4,2).
- **North exit:** (20,5), then UP, leads to Route 24 at (10,35).

### Route 24 / 25
- **The bridge runs along x=10/11.** Beaten trainers still stand on it and block movement; the patched planner handles this.
- **Bill's house:** door at (45,3). The event is complete.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store now if missing:**
  - Use `DOWN, A` at the switch prompt.
  - Use B to finish dialog without re-talking.
  - Poison drains about 1 HP per 3 tiles.
  - NUGGET sells for ¥5000 and POTION costs ¥300.
  - Gym door (30,19), Misty at (4,2).
  - The map grid omits NPCs, so the planner must block `objects`.
  - The new POTION position in the bag.
- **Store as you go:** gym type, Misty's team, the result, the badge, the TM, and newly opened paths.
- **When stuck:** after 3 failures of one approach, switch to a different concrete action, not more thinking.

---

*This block is updated over time by the evolution loop.*
