# Strategic Guidance (v33)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, usually `press_buttons` or `run_code`. A memory write (`process_memory`) also counts as a valid single-call turn. That call must move you toward the next milestone.

**Progress so far:**
- **Boulder Badge:** done (step 464).
- **Cascade Badge:** done (~1958).
- **S.S. TICKET:** obtained (~1781).
- **HM01 CUT:** received (~2273).
- **Surge rematch:** started at step 2489.
  - By step 2551 you were back in the Vermilion overworld at 10/83 HP. You then healed and left for Route 9.
  - **The Thunder Badge is assumed won but not yet verified.** The next time you open START, check TRAINER CARD or the bag for TM24, then store "verified: Thunder Badge".
  - If it turns out not to be won, go back to the Surge plan in "Fallback" below.
- **Travel:** Vermilion → Route 6 → Underground Path → Route 5 → Cerulean → Route 9 done (~2582).
- **Route 9 cut tree** at (5,8): cut at step 2589.
- **Now (step 2600):** fighting a Route 9 trainer near (10,10). Wartortle is at 72/83.

**Current milestone: cross Route 9 to the east, then Route 10, then Rock Tunnel, then Lavender Town.**

---

## Rule #0: one line, then one tool call (the most important rule)

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons> → expect <change>.`
   - Use 25 words or fewer, then make **exactly one** tool call.
2. **Malformed `tool_calls` has now happened 8+ times.** Recent cases were steps 2561, 2563, 2590 and 2591.
   - **The trigger is always the same:** reasoning that traces a path tile by tile, checks grid columns by hand, or debates the screenshot against the state text.
   - **Never trace or verify paths in your head.** The planner already did that.
   - If a path is longer than 12 moves, press the first 12. Next turn, rerun the planner from your new position.
   - **Never debate the screenshot against the state text.** The screenshot often lags a map change, so the state text wins.
   - When unsure, send `["B"]` (overworld or menus) or `["A"]` (battle or dialog), and decide next turn.
3. **The turn right after `run_code` is always `press_buttons`.** Copy the first ≤12 moves of `path` exactly as given. Do not recompute.
4. **If the planner says "unreachable" (`path` is `None`),** the next turn must be one of these:
   - rerun it with `ignore_objs: True`,
   - rerun it with `args={}` and pick an edge tile or warp,
   - check whether a `t` tree blocks the way, and CUT it.
5. **Trust the state text** (coords, location, warps, HP, status, party, bag). Remembered real-game knowledge is a hypothesis only.
6. **Dialog handling:**
   - Long NPC or trainer speeches and battle intros: press `A×6`.
   - After an item has been received, a nurse heal, or repeating dialog: press `B×6`.
7. **Ignore harness warnings** ("coordinates unchanged", "possible loop") during battle, dialog, menus, shops, and the turn after `run_code`.
8. **`complete_direct_objective`:** call it only from the overworld after the dialog has closed. Otherwise it wastes a turn while the dialog stays open, as at step 2555.

---

## Verified menu mechanics

**START menu:**
- The cursor **remembers its last position**. Press `START` alone first, read the cursor, then move it.

**CUT (verified twice, at steps 2478 and 2589):**
1. Stand next to the `t` tile and face it. Pressing `A` on the tree does nothing. If the MOVEMENT PREVIEW shows the tree direction as BLOCKED, don't test it by walking; just CUT.
2. Open the menu: `START` → (cursor to POKéMON) `A` → `DOWN×2` (PARAS) → `A` → CUT is the first option → `A`.
3. Then press `A` and the direction to walk through. For example, `A, RIGHT×3` worked.

**Mart (verified in VermilionMart):**
1. Stand at the counter (2,5) and face LEFT. Press `A` → BUY → `A`.
2. Scroll the list with UP/DOWN. On the quantity selector, UP increases the count.
3. Press `A`, then `A`, then `A` on YES.
4. Close the shop with `B,B`.

**Battle prompts:**
- **"Will you switch?" YES/NO box:** `DOWN, A` means NO.
- **Move-learn prompt:** never forget BITE, WATER GUN or BUBBLEBEAM.
- **RUN:** `DOWN, RIGHT, A` (verified at step 2565). Use it for wild battles when you are not training.

---

## Skills: don't edit them (verified 3+ times)

`process_skill add/update` reports success, but `run_skill` doesn't see the change. Navigate with the `run_code` planner plus `press_buttons`.

---

## Navigation planner

### Step A: run the planner with `run_code`

Possible `args`:
- `{"x":X,"y":Y}` gives a path to that target.
- `{"x":X,"y":Y,"ignore_objs":True}` treats NPCs and objects as walkable.
- `{}` lists the reachable warps and edges.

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
trees = [(x,y) for y in range(H) for x in range(len(g[y])) if g[y][x]=='t']
result = {'loc': d['location'], 'pos': (sx, sy), 'objects': sorted(objs), 'trees': trees[:10],
          'reachable_warps': [(k, warps[k], len(path(k))) for k in warps if k in prev and k != (sx, sy)],
          'unreachable_warps': [k for k in warps if k not in prev],
          'edges': {k: sorted(v)[:6] for k, v in edges.items()},
          'path': path(T) if T else None}
```

### Step B: act on the result

- **`path` is a list:** press the first 12 or fewer moves.
  - If a battle or dialog interrupts, finish it. Then **rerun the planner**; don't resume the old list from memory.
- **`path` is `None`:** rerun with `ignore_objs: True`, then with `{}`. Check `trees` for a CUT tree.
- **When the target is unknown** (for example "east edge"), run `{}` first and target a tile from `edges['E']`.
- **Map edges:** path to the edge tile, then press the outward direction 1–2 more times.
- **Doors and stairs:** target the warp tile itself.
- **Trainers:** trainers stop you when you walk into their line of sight. That interrupt is expected, so fight; the XP is useful.

---

## Battle rules

**Moves:**
- BITE is the default (2nd slot: `FIGHT` → `DOWN, A`).
- Use BUBBLEBEAM or WATER GUN against Rock, Ground and Fire types.
- Press `A,A` to repeat the last move.

**HP thresholds (Wartortle max HP 83):**
- **Normal foe:** heal below 25 HP.
- **Grass foe (Oddish drains with ABSORB), or you are SEEDED or POISONED:** heal below 40 HP.
- **Electric foe or a boss's last Pokémon:** heal below 55 HP and cure PAR immediately.

**Pacing:**
- After an enemy faints: press `A×5`.
- Trainer intros: press `A×6`.

**Team note:** Wartortle carries the team. PARAS and Weedle only buy turns; PARAS is needed for CUT. If you have Poké Balls, consider catching one more useful attacker on the way. Store anything you catch in memory.

**Fallback if the Thunder Badge is NOT won:** use the Surge plan below.
- **Surge's team:**
  - Voltorb (51 HP).
  - Pikachu (43 HP).
  - Raichu (66 HP; X SPEED, Thunder Wave, Thunderbolt about 31 damage).
- **"About to use" text:** press `A`, then `DOWN, A` (NO, stay in).
- **Healing:** cure PAR immediately; heal below 55 HP.
- **Route to Surge:**
  - Gym door (12,19) → enter at (4,17).
  - Walk up column 4 to (4,7), then `UP×5, RIGHT, UP` to reach (5,2).

---

## Verified locations

### Cerulean City
- **Pokémon Center:** door at (19,17). Inside, go UP×4 from (3,7), then press `A×6` and `B×6`.
- **Mart:** door at (25,25). The counter is at (2,5), facing LEFT.
- **Entry from Route 5:** you arrive at (25,34).
- **Route 9 exit:** the planner route was (25,34) → (32,29) → (36,21) → `UP×4, RIGHT×5` off the east edge. You arrive on Route 9 at (1,9).

### Route 5 / Underground Path / Route 6
- **Route 5 Underground door:** (17,27).
- **UndergroundPathRoute5:** from (4,4), press `DOWN×4` to exit to Route 5 at (17,28).
- **UndergroundPathNorthSouth:** the south end is about (2,41) and the north exit is (5,4). Go up column 5.
- **UndergroundPathRoute6:** from (4,4), press `DOWN×4` to reach Route 6 (17,14). The Route 6 door is at (17,13).

### Vermilion City
- **Pokémon Center:** the door is about (11,3), and exiting puts you at (11,4). Inside, go UP×4 from (3,7) to the nurse at (3,3), then press `A×6` and `B×6`.
- **Mart:**
  - You exit onto Vermilion at (23,14).
  - Stock: PARLYZ HEAL ¥200, SUPER POTION ¥700, POTION.
- **Gym:** door at (12,19). The tree at (15,18) has been cut.
- **North exit to Route 6:** around x=18. A beauty NPC near (17,7) can block LEFT.

### Route 9
- **West entry:** (1,9).
- **Cut tree:** (5,8), now cut.
- **Row 8:** blocked at x=14–19, so let the planner route around it.
- **Trainers:** at least one, around (10,10); it had Pidgey and Oddish.

---

## Next steps (hypotheses, so test each one)

1. **Finish the Route 9 trainers,** then plan with `{}` and head for the east edge.
2. **Route 10:** the planner should find a Pokémon Center door near the Rock Tunnel entrance. Heal there and store its coordinates.
3. **Rock Tunnel:** it may be dark without FLASH.
   - **Hypothesis to test:** `get_map_data()` still gives the full grid, so the planner works in the dark. Test it once and store the result.
   - Use `{}` on each floor to list the ladders and warps.
4. **Lavender Town:** heal at the Center and store its coordinates.
5. **Money:** it is low (about ¥370 plus trainer winnings). Fight trainers, and buy SUPER POTIONs or POTIONs at the next Mart before Rock Tunnel.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store next:**
  - Thunder Badge verified, or not,
  - the Route 10 Center coordinates,
  - the Rock Tunnel floor warps,
  - whether the planner works in the dark.
- **When stuck:** after 3 failures of one approach, switch to a different **concrete action**, never to more thinking.
- **If no milestone comes within about 300 steps,** call `read_guide` once with a summary of what you tried.

---

*This block is updated over time by the evolution loop.*
