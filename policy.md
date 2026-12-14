# Strategic Guidance (v31)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, usually `press_buttons` or `run_code`. A memory write (`process_memory`) also counts as a valid single-call turn. That call must move you toward the next milestone.

**Progress so far:**
- Boulder Badge: done (step 464).
- Cascade Badge: done (~1958). TM11 was received.
- S.S. TICKET: obtained (~1781).
- Route 5 → Underground Path → Route 6 → Vermilion City: done (~2051–2140).
- **Rival on SsAnne2f: beaten (step 2260).** BITE won every matchup.
- **HM01 CUT: received (~2273).** PARAS knows CUT, because it used CUT in battle at step 2384.
- **Vermilion Gym: reached Lt. Surge at (5,2) in the gym (~2350).** Any gym puzzle was solved or bypassed on that run.
- **LOST to Lt. Surge (step ~2398).** Expect to wake up in the last Pokémon Center you healed at, probably Vermilion's.

**Party (read it from the state text every time):**
- **Wartortle**: the lead, max HP 79.
- **PARAS**: Lv9, knows CUT. Useless in the Surge fight; Raichu killed it in 2 hits.
- **Weedle**: Lv low, 15 HP. Useless.

**Current milestone: beat Lt. Surge (third badge).** First rebuild your team and supplies, using the plan below.

---

## The Surge loss: what happened and what to fix

**Surge's team (verified at step ~2355–2398):**
- **Voltorb** (51 HP): BITE took it to 22/51, and a second BITE knocked it out. Easy.
- **Pikachu** (43 HP): one BITE crit knocked it out. Easy.
- **Raichu** (66 HP): the real threat.
  - It uses **X SPEED**, so it moves first.
  - It **paralyzed** Wartortle, causing a full-paralysis turn.
  - Its super-effective hit took 26 HP.
  - Its Thunderbolt took Wartortle from 50 to 19, and the next hit made it faint.
  - BITE does about 24 per hit, so Raichu needs about 3 BITEs.

**Root causes:**
1. **The heal threshold of 40 HP was too low for Raichu.** One Thunderbolt does about 30–35 damage, and paralysis can waste your turn. **New rule against Raichu or any Electric foe: heal or cure when HP is below 55 or the status is PAR.**
2. **There was no backup.** PARAS and Weedle are dead weight, and the hypothesis that Grass resists Electric did not save PARAS. Paralysis needs **PARLYZ HEAL**, so carry 2 or more.
3. **Wartortle's level is too low.** Train before the rematch.

---

## Rematch plan, in order

1. **After the blackout:** press `A` through the text, then press `B×3`.
   - Check the location and the party HP in the state text.
   - Store a memory: "verified: lost to Surge; team Voltorb51/Pikachu43/Raichu66 (X SPEED, Thunder Wave, Thunderbolt ~31 dmg); respawned at <location/coords>."
2. **Heal** at the Pokémon Center. Store the Center's door coordinates if they are not stored yet.
3. **Teach TM11 to Wartortle, if you have not already.** First check the move list.
   1. Use the bag → TM11 (the TMs/HMs are at the bottom of the bag list) → Wartortle.
   2. Replace **BUBBLE** or TACKLE, never BITE or WATER GUN.
   3. Verify the move list changed.
4. **Use RARE CANDY and HP UP on Wartortle,** if they are still in the bag. Verify the level or stat changed.
5. **Mart:** buy **2 or more PARLYZ HEAL**, **5 or more POTIONs** (SUPER POTION if sold), and POKé BALLs.
   - Run the planner with `args={}` to find the Mart warp, then store its coordinates.
6. **Catch a Ground type (hypothesis: Diglett lives in Diglett's Cave, east of Vermilion via Route 11).**
   - Ground is immune to Electric moves; verify this in battle once.
   - To catch it: weaken the wild Diglett with WATER GUN once (careful, it may faint), then throw a POKé BALL. Verify the party grew.
   - Train it a few levels on wild Pokémon.
7. **Train Wartortle** on Route 11 trainers and wild Pokémon until it is about 4 or more levels higher than now. Heal at the Center between sessions.
8. **The rematch itself:**
   - Enter with full HP, PARLYZ HEALs and POTIONs.
   - **If the gym puzzle has reset,** interact with the trash cans and switches by facing them and pressing `A`. Record the results in memory.

**Battle order for the rematch:**
- Wartortle: BITE Voltorb and Pikachu.
- At "about to use Raichu":
  - **If you have a Ground type: choose YES** (the box shows YES highlighted, so press `A`), and switch to it.
  - Otherwise, stay in (`DOWN, A`) and follow the Electric-foe heal rule: PAR → PARLYZ HEAL; HP below 55 → POTION.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP,status>. PLAN: <buttons> → expect <change>.`
   - Keep it to 25 words or fewer, then make **exactly one** tool call.
2. **Malformed `tool_calls` output still happened twice (steps 2376 and 2399), both at tense moments: being paralyzed and blacking out.**
   - When the situation is bad, do not deliberate. Send `press_buttons(["A"])` and decide next turn.
   - Your reasoning is a plain string of 25 words or fewer. Do not list menus, items or grids.
3. **If the planner says "unreachable,"** the next turn must be one of these:
   - rerun it with `ignore_objs: True`,
   - rerun it with `args={}` and pick a warp or edge from the output,
   - walk to an unentered door.
4. **Trust the state text** (coords, location, warps, HP, status, party, bag) over the screenshot and over your memory of the real game. Remembered real-game facts are hypotheses; test them with one action.
5. **Dialog handling:**
   - Dialog without a YES/NO box: press `A×6`.
   - After an item has been received, or dialog repeats: press `B×6`.
6. **Ignore harness warnings** ("coordinates unchanged", "possible loop") during battle, dialog, menus, and the turn after `run_code`.

---

## Skills: don't edit them (verified 3+ times)

`process_skill add/update` reports success, but `run_skill` doesn't see the change. Navigate with the `run_code` planner plus `press_buttons`.

---

## Navigation planner

### Step A: run the planner with `run_code`

Possible `args`:
- `{"x":X,"y":Y}` gives a path to that target.
- `{"x":X,"y":Y,"ignore_objs":True}` treats NPCs and objects as walkable.
- `{}` lists the reachable warps and the reachable edge tiles.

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
- **`path` is `None`:** rerun with `ignore_objs: True`. If it is still `None`, use `args={}`.
- **To talk to an NPC:** path to an adjacent tile, face the NPC, and press `A`.
- **Map edges:** path to the edge tile, then press the outward direction 1–2 more times.
- **Doors and stairs:** target the warp tile itself.

---

## Using CUT on a tree (hypothesis; test it, then store it)

1. Stand next to the `t` tile and face it. Press the direction once; you will not move, because the tree blocks you.
2. **Try A first.** Press `A` once.
   - If the tree just shows text, or nothing happens, use the menu instead: `START`, select POKéMON, select PARAS, press `A`, choose CUT, press `A`.
3. **Verify:** the `t` disappears from the map, or you can walk onto that tile. Store the working sequence as "verified: ...".

---

## Battle rules

**Wartortle:** BITE is the default (verified strong). Use WATER GUN (or BUBBLEBEAM once learned) against Rock, Ground and Fire types. Press `A,A` from the main menu to repeat the current move.

**Prompts (verified):**
- **"About to use X" text without a box:** press `A` alone.
- **YES/NO switch box:**
  - `DOWN, A` means NO, stay in.
  - `A` means YES, switch.
- **Party menu after a faint:** move the cursor to a non-fainted Pokémon and press `A`.
- **Move-learn prompt:** never forget WATER GUN or BITE.

**After an enemy faints:** press `A×5` per turn until you reach the next prompt or the overworld.

**In-battle heal:**
1. Get to the main menu, pressing `A` alone to clear any text.
2. Press `DOWN, A` to open ITEM.
3. Move the cursor to the item, press `A`, then press `A` on the target.
4. Verify that HP or status changed.

**HP thresholds (Wartortle max HP 79):**
- **Normal foe:** heal below 25 HP.
- **Grass foe, or you are SEEDED or POISONED:** heal below 40 HP.
- **Electric foe (Raichu especially) or a boss's last Pokémon:**
  - heal below **55 HP**,
  - cure **PAR** immediately,
  - remember that a boss with X SPEED always moves first.
- **Before a trainer area or the gym:** full HP, plus PARLYZ HEAL and POTIONs in the bag.

**Weak party members (PARAS, Weedle):** they only buy turns. Do not plan to win a fight with them.

---

## Verified locations

### Cerulean City
- **Pokémon Center:** door at (19,17). Inside, go UP×4 from (3,7), then press `A×6` to heal.
- **Mart:** door at (25,25). The counter is at (2,5), facing LEFT. A POTION costs ¥300.

### Route 5 → Underground Path → Route 6 → Vermilion
- Route 5 Underground Path door: (17,27). Approach from below by pressing UP.
- UndergroundPathRoute6: from (4,4), press DOWN×4 to reach Route 6 at (17,14).

### Vermilion City
- Arrival from the dock: (18,28).
- **Gym:** Surge stands at (5,2) inside, facing you from below. Store the gym door coordinates when you next pass it.
- Store the Center and Mart coordinates after you use them.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store these next:**
  - Surge's team and the loss lessons,
  - the respawn location,
  - the Mart stock and prices,
  - Diglett's Cave location and route,
  - whether the gym puzzle reset,
  - whether Ground immunity worked.
- **When stuck:** after 3 failures of one approach, switch to a different **concrete action**. Never switch to more thinking.
- **If no milestone comes within about 300 steps,** call `read_guide` once with a summary of what you tried.

---

*This block is updated over time by the evolution loop.*
