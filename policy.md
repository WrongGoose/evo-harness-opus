# Strategic Guidance (v32)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, usually `press_buttons` or `run_code`. A memory write (`process_memory`) also counts as a valid single-call turn. That call must move you toward the next milestone.

**Progress so far:**
- **Boulder Badge:** done (step 464).
- **Cascade Badge:** done (~1958).
- **S.S. TICKET:** obtained (~1781).
- **Travel:** Route 5 → Underground Path → Route 6 → Vermilion done (~2140).
- **Rival on SsAnne2f:** beaten (2260).
- **HM01 CUT:** received (~2273).
- **First attempt at Lt. Surge:** lost (~2398).
- **Rebuild after the loss (steps 2400–2468):**
  - Wartortle trained to **Lv30** (max HP 83).
  - Wartortle learned **BUBBLEBEAM**.
  - Bought **2 PARLYZ HEAL** and **2 SUPER POTION**. Money left: ¥370.
- **Vermilion tree:** cut (2479). **Surge rematch started at step 2489.** Voltorb is knocked out, and Pikachu is next.

**Current milestone: finish the Surge rematch and win the Thunder Badge.**

---

## Live battle plan: Surge rematch, in progress

**Surge's team (verified):**
- **Voltorb** (51 HP): done.
- **Pikachu** (43 HP): BITE or BUBBLEBEAM knocks it out in about 1–2 hits.
- **Raichu** (66 HP): the threat.
  - Surge uses **X SPEED**, so his Pokémon moves first.
  - Raichu uses Thunder Wave, which causes **PAR**.
  - Its Thunderbolt does about 31 damage.

**Turn by turn:**
1. **At the "about to use X" text:** press `A` alone.
   - The YES/NO box then appears. Press `DOWN, A` (NO, stay in). You have no Ground type, so never switch.
2. **Attack:** use BITE, or BUBBLEBEAM if it shows more damage. Press `A,A` to repeat the last move.
   - Note the damage each attack does on the first Raichu turn and keep using the stronger move.
3. **Heal rule against Raichu, checked every turn before attacking:**
   - **Status PAR:** use PARLYZ HEAL.
   - **HP below 55:** use SUPER POTION.
   - **Steps:** `DOWN, A` → ITEM. Move the cursor to the item, press `A`, then press `A` on Wartortle. Verify that the HP or status changed.
4. **After Raichu faints:** press `A×6` per turn until you reach the overworld.
5. **Verify the win:** the bag should show TM24, or the badge count should go up.
6. **Then store a memory:** "verified: beat Surge at step N; Wartortle Lv30 BITE/BUBBLEBEAM; used X potions."

**If you lose again:**
1. Respawn, then press `B×3` and heal at the Center.
2. Train Wartortle on Route 11 to Lv34 or higher.
3. Buy more SUPER POTIONs. Money is low, so fight trainers first.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP,status>. PLAN: <buttons> → expect <change>.`
   - Keep it to 25 words or fewer, then make **exactly one** tool call.
2. **Malformed `tool_calls` output has happened 4 times.** The last two were at step 2467, right after closing a shop, and at step 2474, after a long debate about whether the screenshot or the grid was right.
   - **Never write more than one sentence.** Never debate the screenshot against the grid. The state text wins: act on it.
   - When unsure, send `press_buttons(["B"])` (overworld or menus) or `["A"]` (battle or dialog), and decide next turn.
3. **If the planner says "unreachable,"** the next turn must be one of these:
   - rerun it with `ignore_objs: True`,
   - rerun it with `args={}`,
   - walk to an unentered door.
4. **Trust the state text** (coords, location, warps, HP, status, party, bag). Your memory of the real game gives hypotheses only; test them with one action.
5. **Dialog handling:**
   - Long NPC or trainer speeches: press `A×6` per turn, not `A×3`. Surge's intro took 6 turns at `A×3`.
   - After an item has been received, or dialog repeats: press `B×6`.
6. **Ignore harness warnings** ("coordinates unchanged", "possible loop") during battle, dialog, menus, shops, and the turn after `run_code`.

---

## Verified menu mechanics

**START menu:**
- The cursor **remembers its last position**. At step 2471, pressing `START, DOWN, A` opened the Trainer Card by mistake.
- **Always press `START` alone first**, read where the cursor is, then move it to POKéMON in the next turn.

**CUT (verified at step 2478):**
1. Face the `t` tile. Pressing `A` on the tree does nothing.
2. Use the menu: `START` → POKéMON → PARAS (3rd slot, `DOWN×2`) → `A` → CUT → `A` → then `A` to clear the text.
3. The tree tile becomes walkable.

**Mart (verified in VermilionMart):**
1. Stand at the counter (2,5) and face LEFT. Press `A` → BUY → `A`.
2. Scroll the list with UP/DOWN.
3. On the quantity selector, UP increases the count. Press `A`, then `A` on the price text, then `A` on YES.
4. Close the shop with `B,B`.

**Battle prompts:**
- **YES/NO switch box:** `DOWN, A` means NO; `A` means YES.
- **Move-learn prompt:** never forget BITE, WATER GUN or BUBBLEBEAM.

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
- **`path` is `None`:** rerun with `ignore_objs: True`, then with `args={}`.
- **To talk to an NPC:** path to an adjacent tile, face the NPC, and press `A`.
- **Map edges:** path to the edge tile, then press the outward direction 1–2 more times.
- **Doors and stairs:** target the warp tile itself.

---

## Battle rules (general)

**Moves:**
- BITE is the default.
- Use BUBBLEBEAM or WATER GUN against Rock, Ground and Fire types.
- Press `A,A` to repeat the last move.

**HP thresholds (Wartortle max HP 83):**
- **Normal foe:** heal below 25 HP.
- **Grass foe, or you are SEEDED or POISONED:** heal below 40 HP.
- **Electric foe, or a boss's last Pokémon:**
  - heal below **55 HP**,
  - cure PAR immediately.

**After an enemy faints:** press `A×5` per turn.

**PARAS and Weedle:** they only buy turns. PARAS is needed for CUT.

---

## Verified locations

### Cerulean City
- **Pokémon Center:** door at (19,17). Inside, go UP×4 from (3,7), then press `A×6` to heal.
- **Mart:** door at (25,25). The counter is at (2,5), facing LEFT. A POTION costs ¥300.

### Route 5 / Route 6
- Route 5 Underground Path door: (17,27). Approach from below by pressing UP.
- UndergroundPathRoute6: from (4,4), press DOWN×4 to reach Route 6 at (17,14).

### Vermilion City
- **Arrival from the dock:** (18,28).
- **Mart:**
  - You exit onto Vermilion at (23,14).
  - Inside, the counter is at (2,5) facing LEFT, and the exit is about (3,7).
  - Stock: PARLYZ HEAL ¥200, SUPER POTION ¥700, ICE HEAL, POTION.
- **Gym:**
  - The cut tree was at (15,18). Stand at (14,18) facing RIGHT to cut it.
  - The gym door is at (12,19). The route from the tree is `R, D, D, L×3, UP`.
- **Inside the gym:**
  - Enter at (4,17) and walk up column 4 to (4,7).
  - Then press `UP×5, RIGHT, UP` to reach Surge at (5,2).
  - No puzzle blocked this route.

---

## After the Thunder Badge (hypotheses, so test each one)

1. Heal at the Vermilion Center and store its door coordinates.
2. **Next milestone (unverified):** go back north to Cerulean, then east to Route 9 (a CUT tree may block it), then Rock Tunnel, then Lavender Town.
   - Rock Tunnel is dark, so FLASH may help, but it is not required.
   - Check Route 9 and Route 11 with the planner's `args={}`.
3. Train Wartortle on trainers along the way, since money is low (¥370).

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store next:**
  - the Surge result,
  - the Vermilion Center coordinates,
  - the Route 9 / Rock Tunnel route.
- **When stuck:** after 3 failures of one approach, switch to a different **concrete action**, never to more thinking.
- **If no milestone comes within about 300 steps,** call `read_guide` once with a summary of what you tried.

---

*This block is updated over time by the evolution loop.*
