# Strategic Guidance (v28)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, usually `press_buttons` or `run_code`. A memory write (`process_memory`) is also a valid single-call turn. That call must move you toward the next milestone.

**Progress so far:**
- Boulder Badge: done (step 464).
- Cascade Badge: done (step ~1958). TM11 was received.
- S.S. TICKET: obtained (~1781).
- Route 5 → Underground Path → Route 6: crossed (steps 2051–2058).
  - The Cerulean south blocker was solved somewhere around steps 2000–2050.
- Route 6 trainers fought from step 2059 onward:
  - Bug Catcher at (17,26): beaten.
  - Jr. Trainer at (9,30): beaten.
  - A third trainer at about (9,31): in battle at step 2100. Spearow fainted and Raticate was coming out.
- **Status at step 2100:** Wartortle has **22/77 HP and is POISONED**. Max HP is now 77.

**Current milestone:** reach **Vermilion City**, which is south of Route 6. Then:
- heal,
- use the S.S. TICKET at the port (hypothesis),
- get the third badge.

---

## What happened in steps 2051–2100

**What worked (keep doing it):**
- **Short manual chains in a straight line worked well through simple maps** (Route 5 → Underground → Route 6). Examples: `DOWN×18` in the underground and `DOWN×4` out of buildings.
  - Use the planner only when a move is blocked or the route is unclear.
- One-line ANALYZE/PLAN battle turns.
- Declining the switch prompt with `DOWN, A`.
- Pressing `A×5` after a faint.

**Failures to fix:**

1. **Poison was ignored for 40 steps.**
   - Butterfree poisoned Wartortle around step 2063. HP fell from 69 to 22 over three battles plus walking, and the agent never healed.
   - **Rule:** if the state shows PSN and HP is below 50%, use a POTION before walking more than about 10 tiles. Head straight for the next Pokémon Center and skip optional trainers.
   - Line of sight can force a trainer battle. If HP is below 25 when that happens, heal on the first turn.

2. **The wrong button sequence was used to open the bag (step 2097).**
   - The agent pressed `A, DOWN, A` at the main battle menu. The first `A` entered FIGHT, so the sequence fired a move instead of opening ITEM.
   - **The main battle menu is a 2×2 grid:** FIGHT (top-left), PKMN (top-right), ITEM (bottom-left), RUN (bottom-right).
   - **When the main menu is showing,** open the bag with `DOWN, A`.
   - **When text is still scrolling,** first press `A` alone in one turn. Then in the next turn, press `DOWN, A`.

3. **A malformed multi-`tool_calls` output appeared again (step 2052).**
   - Exactly ONE tool call per turn. Never more.

4. **The switch prompt cost 2 turns every time.**
   - Pressing `A, DOWN, A` while text is still showing often lands the `DOWN` before YES/NO appears.
   - **Rule:**
     - If the "will change Pokémon?" YES/NO box is visible, press `DOWN, A`.
     - If only the "about to use X" text is visible, press `A` alone.
   - **Hypothesis to test once:** pressing `B` on the YES/NO box means NO. If that is verified, store it in memory.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,status>. PLAN: <buttons> → expect <change>.`
   - Use 15 words or fewer, then make **exactly one** tool call.
2. **Hard stop on deliberation.** You are deliberating if any of these happen:
   - your reasoning mentions grid rows or columns,
   - you write "I recall" or "in Pokemon Red",
   - you write more than 2 sentences.

   When that happens, stop and do this instead: run the planner with `args={}` and go to the first unentered reachable warp, or one of the edges it lists.
3. **If the planner says "unreachable,"** the next turn must be one of these:
   - rerun it with `ignore_objs: True`,
   - rerun it with `args={}` and pick a warp or edge from the output,
   - walk to an unentered door.
4. **Trust the state text** (coords, location, warps, HP, status, party, bag) over the screenshot and over your memory of the real game.
   - The **objects** list is the exception, because it can be stale. Verify a "blocker" by walking into it.
5. **Remembered real-game facts are hypotheses.** Test them with one action, never with prose.
6. **Dialog without a YES/NO box:** press `A×6`.
   - If you are repeating dialog, or already have the item, press `B×6`.
7. **Ignore harness warnings** ("same location", "coordinates unchanged", "possible loop") during battle, dialog, menus, and the turn after `run_code`.

---

## Skills: don't edit them (verified 3+ times)

`process_skill add/update` reports success, but `run_skill` doesn't see the change. Navigate with the `run_code` planner plus `press_buttons`.

---

## Navigation planner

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
  - If a trainer interrupts, fight, then **rerun the planner** (or just continue if the route is a straight line).
- **`path` is `None`:** rerun with `ignore_objs: True`. If it is still `None`, use `args={}` and go to a reachable warp or edge.
- **To talk to an NPC:** path to an adjacent tile, face the NPC, and press A.
- **Map edges:** path to the reachable edge tile, then press the outward direction 1–2 more times.
- **Doors and holes:** target the warp tile itself.
- **Cuttable trees (`t`):** treat them as walls until you have CUT.

---

## Battle rules

**Wartortle's moves:** TACKLE, BITE, BUBBLE, WATER GUN, unless TM11 has been taught. The state shows the current moves, so check them. The cursor remembers the last move used.

**Default attacks:**
- **BITE** for normal fights and against Water and Psychic types. To pick it from WATER GUN, press `A, UP, UP, A`.
- **WATER GUN** against Rock, Ground and Fire types. To pick it from BITE, press `A, DOWN, DOWN, A`.
- **Later turns:** press `A, A` to repeat the current move. This only works when the main battle menu is showing.

**Prompts:**
- **Switch prompt:**
  - When the YES/NO box is visible, press `DOWN, A`.
  - When only text is showing, press `A` alone.
  - If the party menu opens, press `B`.
- **Level-up move prompt:** never forget WATER GUN or BITE. Forget BUBBLE first, then TACKLE.

**After an enemy faints:** press `A×5` per turn until you are back in the overworld.

**In-battle POTION** (fixed sequence):
1. Wait until the main menu (FIGHT/PKMN/ITEM/RUN) is showing. If text is still on screen, press `A` alone first.
2. Press `DOWN, A` to open ITEM.
3. Read the cursor, move to POTION, and press `A`. Then press `A` on Wartortle.
4. Verify that HP rose by about 20. If it did, store "verified: in-battle potion = DOWN,A,...".

**Overworld POTION:**
1. `START, DOWN, DOWN, A`.
2. Read the bag and move the cursor to POTION, which is near the end of the list.
3. `A, A`.
4. `A, B×5`.

**HP thresholds (max HP 77):**
- Use a POTION below **25 HP** in battle.
- Use a POTION below **35 HP** before walking into an area with trainers.
- **Poison:** HP drains while you walk. With PSN, go straight to the nearest Center.
  - **Hypothesis:** buy ANTIDOTEs at the next Mart.

---

## Next actions, in order

1. **Finish the current battle vs Raticate:**
   - Wartortle has 22/77 HP and is poisoned.
   - **First turn:** use a POTION with the fixed sequence above. Then attack with BITE.
2. **After the battle:** walk south off Route 6 (DOWN from about x=9). Expect **Vermilion City**.
   - Avoid other trainers if possible.
3. **Vermilion:**
   - Run the planner with `args={}`.
   - Find and enter the Pokémon Center first. A Center door is usually a `D` warp leading to a POKECENTER map.
   - Heal with `A×6` at the counter. Verify that HP is 77/77 and PSN is gone.
4. **Memory turn:** store the verified route and the Vermilion Center door coords:
   - "verified: Route5 door (17,27) → inside (3,7) UP,UP,RIGHT,UP → underground (5,4) → walk DOWN to exit → Route6 building (4,4) DOWN×4 → Route6 (17,14) → south edge."
   - Also store the in-battle bag fix.
5. **Mart (if one exists):** buy 3–4 ANTIDOTEs and a few POTIONs.
6. **TM11:** in a calm moment, teach it to Wartortle, replacing **BUBBLE**.
   - Verify the move list changed.
   - Store the new move order and cursor sequences.
7. **Port (hypothesis):** the S.S. TICKET opens a ship at the south docks.
   - Board it and explore.
   - Talk to NPCs and the captain; a hypothesized HM (CUT) is there.
   - Store whatever you get.
8. **Vermilion Gym (hypothesis):**
   - It may be behind a cuttable tree, so it needs CUT.
   - The leader likely uses Electric types, which hit Water hard. Level up and heal before challenging.
9. **If no milestone comes within about 300 steps,** call `read_guide` once with a summary of what you tried.

---

## Verified locations

### Cerulean City
- **Pokémon Center:**
  - Door at (19,17).
  - Inside, go UP×4 from (3,7), then press `A×6` to heal.
  - Leave with `B×8`, then DOWN×5.
- **Mart:**
  - Door at (25,25).
  - The counter is at (2,5), facing LEFT.
  - SELL: `DOWN, A`. BUY: a POTION costs ¥300.
- **Gym:** door at (30,19). Misty is beaten.
- **Trashed house:**
  - Front door at (27,11).
  - The guard objects at (27,12)/(28,12) are passable.
- **North exit:** (20,5), then UP, leads to Route 24.

### Route 5 → Route 6 (verified steps 2051–2058)
- Route 5 Underground Path door: (17,27). Approach from below by pressing UP.
- UndergroundPathRoute5: from (3,7), press UP, UP, RIGHT, UP to reach the underground.
- UndergroundPathNorthSouth: from (5,4), walk DOWN about 37 tiles. The exit is near (2,41).
- UndergroundPathRoute6: from (4,4), press DOWN×4 to come out on Route 6 at (17,14).
- Route 6 trainers (all beaten):
  - Bug Catcher near (17,26). His Butterfree poisons.
  - Jr. Trainer at about (9,30), with 3 Pidgey.
  - A trainer at about (9,31), with Spearow and Raticate.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store when you next have a calm moment:**
  - the Route 5/6 underground route,
  - the in-battle ITEM fix,
  - the poison lesson,
  - the Vermilion Center and Mart coordinates,
  - the result of teaching TM11,
  - what the S.S. TICKET does.
- **When stuck:** after 3 failures of one approach, switch to a different **concrete action**, such as a different warp, a different edge, or talking to an NPC. Never switch to more thinking.

---

*This block is updated over time by the evolution loop.*
