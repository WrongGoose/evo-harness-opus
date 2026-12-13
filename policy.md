# Strategic Guidance (v27)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, usually `press_buttons` or `run_code`. A memory write (`process_memory`) is also a valid single-call turn. That call must move you toward the next milestone.

**Progress so far:**
- Boulder Badge: done (step 464).
- Mt. Moon: escaped (step ~1351).
- Cerulean City: reached (step 1360).
- Rival beaten at the Cerulean north exit (~1451).
- Nugget Bridge cleared and NUGGET received (1588).
- Bill event done and S.S. TICKET received (~1781).
- Sold the NUGGET and bought 10 POTIONs (~1894).
- **CASCADE BADGE won from Misty (step ~1958).** TM11 was received.
- Healed at the Cerulean Center (step 1975). **Wartortle has 74/74 HP.** Moves: TACKLE, BITE, BUBBLE, WATER GUN.
- **Now (step 2000):** inside the **Cerulean Trashed House** at (2,7).
  - The front door is (27,11) in Cerulean.
  - The guards' objects listed at (27,12)/(28,12) were **not** actually blocking. You walked UP through (27,12).
  - A hole in the house wall at about (3,0) is the hypothesized back exit, toward a Rocket at about (30,8) in Cerulean.

**Current milestone:** find the way out of Cerulean toward the next city. The S.S. TICKET hints at a port city.
- **Hypothesis:** the Rocket behind the trashed house guards the path to Cerulean's south half and Route 5.
- The rest of that hypothesized route is Underground Path → Route 6 → Vermilion.
- Verify each piece with the planner and the state text.

---

## What happened in steps 1951–2000

**What worked (keep doing it):**
- **Misty was beaten with BITE spam.** HP fell to 18/74, but no POTION was needed.
  - Using one-line ANALYZE/PLAN turns kept the battle fast.
- The Center heal sequence worked again, and so did planner-chunked walking: gym → Center → (27,13) → house.
- **Testing the "blocking" guard directly worked.** You targeted the object tile and simply walked through it.

**The biggest waste: steps 1978–1995 (17 turns).**
- The planner said the south edge was unreachable.
- The agent then wrote prose for 15 turns. It recalled "real Pokémon Red" layouts and traced grid rows by hand.
- It also emitted malformed multi-`tool_calls` and never pressed a button.
- **Fix (now Rule #0.2):** if the planner says "unreachable", the very next turn is one of these:
  - (a) run the planner with `ignore_objs: True`, or
  - (b) run the planner with `args={}` and read the `edges` / `reachable_warps` output, or
  - (c) walk to the nearest reachable warp or door you haven't entered.
- **Never** reason from memory of the real game about map connectivity.

**Lessons learned:**
1. **The `objects` list can contain stale or hidden NPCs.** Example: the guards at (27,12)/(28,12) were not physically there.
   - If a path is `None`, rerun with `ignore_objs: True`, walk it, and let the game tell you what is blocked.
2. **An unreachable map edge means the way forward is through a door or warp,** or a story blocker (an NPC or Rocket) that has to be cleared.
   - Try unentered doors first.
3. Don't record a milestone and then forget to save it in memory. Right after a badge, spend one turn on `process_memory`.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <buttons> → expect <change>.`
   - Use 15 words or fewer, then make **exactly one** tool call.
2. **Hard stop on deliberation.** You are deliberating if any of these happen:
   - your reasoning mentions grid rows or columns,
   - you write "I recall" or "in Pokemon Red",
   - you write more than 2 sentences.

   When that happens, stop and do this instead: run the planner with `args={}` and pick the first unentered reachable warp, or one of the edges it lists.
   - Never emit multiple `tool_calls`.
3. **Never read grid rows yourself.** Use the planner.
4. **Trust the state text** (coords, location, warps, HP, party, bag) over the screenshot and over your memory of the real game.
   - The **objects** list is the exception, because it can be stale. Verify a "blocker" by walking into it.
5. **Remembered real-game facts are hypotheses.** Test them with one action, never with prose.
6. **Dialog without a YES/NO box:** press `A×6`.
   - If you are repeating dialog, or already have the item, press `B×6`.
7. **Ignore harness warnings** ("same location", "coordinates unchanged", "possible loop") during battle, dialog, menus, and the turn after `run_code`.

---

## Skills: don't edit them (verified 3+ times)

`process_skill add/update` reports success, but `run_skill` doesn't see the change. Navigate with the `run_code` planner plus `press_buttons`.

---

## Navigation planner (v27: optional object-ignore, plus reachable edges)

### Step A: run the planner with `run_code`

Possible `args`:
- `{"x":X,"y":Y}` gives a path to that target.
- `{"x":X,"y":Y,"ignore_objs":True}` gives a path that treats NPCs and objects as walkable. Use it when the normal path is `None`.
- `{}` lists the reachable warps and the reachable tiles on each map edge.

```python
from collections import deque
d = tools['get_map_data'](); g = d['grid']
sx, sy = d['player']['x'], d['player']['y']
H = len(g); W = max(len(r) for r in g)
warps = {(w['x'], w['y']): w.get('dest_map') for w in d.get('warps', [])}
objs = set() if args.get('ignore_objs') else {(o['x'], o['y']) for o in d.get('objects', []) if 'x' in o and 'y' in o}
tx, ty = args.get('x'), args.get('y')
T = (tx, ty) if tx is not None else None
M = {'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
def ok(x, y, dx, dy):
    if (x, y) == T or (x, y) in warps: return True
    if (x, y) in objs: return False
    if y < 0 or y >= H or x < 0 or x >= len(g[y]): return False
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
edges = {'N':[p for p in prev if p[1]==0], 'S':[p for p in prev if p[1]==H-1],
         'W':[p for p in prev if p[0]==0], 'E':[p for p in prev if p[0]==W-1]}
result = {'loc': d['location'], 'pos': (sx, sy), 'objects': sorted(objs),
          'reachable_warps': [(k, warps[k], len(path(k))) for k in warps if k in prev and k != (sx, sy)],
          'unreachable_warps': [k for k in warps if k not in prev],
          'edges': {k: sorted(v)[:6] for k, v in edges.items()},
          'path': path(T) if T else None}
```

### Step B: act on the result

- **`path` is a list:** press it in chunks of 12 or fewer.
  - If a trainer interrupts, fight, then **rerun the planner**.
- **`path` is `None`:** rerun with `ignore_objs: True`. If it is still `None`, the target is truly walled off. Use `args={}` and go to a reachable warp or edge instead.
- **To talk to an NPC:** path to an adjacent tile, face the NPC, and press A.
- **Map edges:** path to the reachable edge tile from `edges`, then press the outward direction 1–2 more times.
  - **Verified:** Cerulean (20,5), then UP×6, arrives at Route 24 (10,35).
- **Doors and holes:** target the warp tile itself.
  - For an interior exit on the top wall, step onto it, then press UP once more if needed.
- **Unknown cuttable trees (`t`):** you have no CUT yet, so treat them as walls.

---

## Battle rules

**Wartortle's moves:** TACKLE, BITE, BUBBLE, WATER GUN. The cursor remembers the last move used.

**Default attacks:**
- **BITE** for normal fights and against Water and Psychic types. To pick it from WATER GUN, press `A, UP, UP, A`.
- **WATER GUN** against Rock, Ground and Fire types. To pick it from BITE, press `A, DOWN, DOWN, A`.
- **Later turns:** press `A, A` to repeat the current move.

**Prompts:**
- **"Trainer is about to use X":** press `DOWN, A` (NO, verified). If the party menu opens, press `B`.
- **Level-up move prompt:** never forget WATER GUN or BITE. Forget BUBBLE first, then TACKLE.

**After an enemy faints:** press `A×5` per turn until you are back in the overworld.

**In-battle POTION** (hypothesis): `DOWN, A` opens the bag. Read the cursor, move to POTION, then press `A`, then `A` on Wartortle. Verify that HP rose.

**Overworld POTION:**
1. `START, DOWN, DOWN, A`.
2. Read the bag and move the cursor to POTION, which is near the end of the list.
3. `A, A`.
4. `A, B×5`.

**HP threshold:** use a POTION below **25 of 74 HP**. You have about 10 POTIONs.

**Rockets** (the hypothesized next fight): their Pokémon are likely Rattata and Ekans types. Use BITE, or WATER GUN if the foe is Rock or Ground.

---

## Next actions, in order

1. **Store the badge first, as one memory turn.** Record: "verified: Cascade Badge from Misty (BITE spam), TM11 received, gym door (30,19), guards at (27,12)/(28,12) passable."
2. **Trashed house:**
   - Run the planner with `args={}`. Take the reachable warp that is not the front door. This should be the wall hole near (3,0).
   - If there is none, talk to the NPCs inside with `A×6`. Then rerun the planner.
3. **Back area of Cerulean:**
   - Approach the Rocket at about (30,8) and battle him.
   - Afterwards, take the item or TM he gives you (`A×6`).
   - Store it in memory.
4. **Then run the planner with `args={}`** from your new position.
   - Check `edges` → 'S' and 'E', plus the reachable warps.
   - Go to the edge or warp that is newly reachable. South is the hypothesis for Route 5.
5. **TM11** (hypothesis: BUBBLEBEAM):
   - When you have a calm moment, open the bag, use TM11 on Wartortle, and replace **BUBBLE**.
   - Verify the move list changed, then store the new move order and the cursor sequences in memory.
6. **Heading south** (hypotheses to verify):
   - Route 5, then the Underground Path (a small building with a door), then Route 6, then Vermilion City, a port that likely uses the S.S. TICKET.
   - Heal at any new Pokémon Center first.
7. **If no milestone comes within about 300 steps,** call `read_guide` once with a summary of what you tried.

---

## Verified locations

### Cerulean City
- **Pokémon Center:**
  - Door at (19,17).
  - Inside, go UP×4 from (3,7), then press `A×6` to heal.
  - Leave with `B×8`, then DOWN×5. You come out at (19,18).
- **Mart:**
  - Door at (25,25).
  - Inside, use the planner to reach (2,5), face LEFT, and press A.
  - **SELL:** `DOWN, A`. A NUGGET sells for ¥5000.
  - **BUY:** a POTION costs ¥300.
  - Exit with `B×4` and DOWN. You come out at (25,26).
- **Gym:**
  - Door at (30,19). The entry tile inside is (4,13) or (5,13).
  - Misty was at (4,2) and is beaten.
- **Trashed house:**
  - Front door at (27,11). The guards at (27,12)/(28,12) are listed as objects but are passable.
  - Inside, you start at (2,7).
- **South half of the city:**
  - A cuttable tree stands at (19,28).
  - The planner shows the south edge is unreachable from the main area. A tree or the Rocket path is the hypothesized blocker.
- **North exit:** (20,5), then UP, leads to Route 24 at (10,35).

### Route 24 / 25
- Bridge at x=10/11, where beaten trainers still stand.
- Bill's house door at (45,3). The event is done.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store now if missing:**
  - Cascade Badge and TM11.
  - Passable stale guard objects.
  - The `ignore_objs` planner trick.
  - The trashed house layout and the back exit.
  - The Rocket result.
  - The newly reachable exits.
  - The POTION position in the bag.
- **When stuck:** after 3 failures of one approach, switch to a different **concrete action**, such as a different warp, a different edge, or talking to an NPC. Never switch to more thinking.

---

*This block is updated over time by the evolution loop.*
