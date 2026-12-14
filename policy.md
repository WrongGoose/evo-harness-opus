# Strategic Guidance (v36)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, usually `press_buttons` or `run_code`. That call must move you toward the next milestone.

**Progress so far:**
- **Badges:** Boulder (step 464) and Cascade (~1958).
- **Key items:** S.S. TICKET (~1781) and HM01 CUT (~2273).
- **Thunder Badge:** assumed won at ~2551 but **not verified**.
  - Next time you open START anyway, check TRAINER CARD and store "verified: Thunder Badge yes/no".
- **Steps 2800–2900:**
  - You healed, then re-entered Rock Tunnel 1F at (15,3).
  - You took the 1F ladder at (37,3), which leads to B1F at (33,25).
  - You beat a PokeManiac on B1F near (26,31) (Geodude, Slowpoke).
  - You ran from about 8 wild battles cleanly.
- **Wartortle:** max HP is now **88**.
- **Now (step 2900):** you are on Rock Tunnel B1F at (17,28), in a trainer battle.
  - The trainer's first Pokémon was Machop; the current one is Oddish 55/55.
  - Wartortle is at 79/88.
  - Your target on this floor is the warp at **(27,3)**, which the planner listed as reachable.

**Current milestone:** Rock Tunnel (B1F → warp (27,3) → further floors) → south exit → Route 10 south → Lavender Town.

---

## Rule #0: one line, then one tool call (the most important rule)

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons> → expect <change>.`
   - Use 25 words or fewer, then make **exactly one** real tool call.
   - Never write the call out as text inside your reasoning.
2. **Malformed `tool_calls` are still happening.** They occurred at steps 2873, 2874, 2883 and 2888.
   - **Every overworld case came right after a battle ended,** when you started re-tracing the old path by hand ("five lefts, one up, eight lefts…").
   - **Banned on the overworld:** counting tiles, re-deriving or resuming an old path, reading map rows, and guessing where a warp leads.
3. **Fixed post-battle rule.** The first overworld turn after **any** battle or dialog is always the same:
   > `run_code` with the planner, using `args={"x":TX,"y":TY}` (the floor's current target, written in "Current milestone" or memory).
   - Your reasoning for that turn is literally: `ANALYZE: overworld <pos>, HP <hp>. PLAN: rerun planner to (TX,TY).`
   - Nothing more.
4. **Turn after `run_code`:** it is always `press_buttons`. Copy the first ≤12 moves from the planner output exactly.
5. **No three non-moving turns in a row on the overworld.** After two `run_code` or `process_memory` turns, the third turn must press buttons.
6. **Copy the planner code exactly; never modify it.**
   - At step 2853 an edited version crashed on tuple keys.
   - The version below returns JSON-safe lists.
7. **Trust the state text** over the screenshot. The screenshot lags, and the cave is dark on screen.
8. **Dialog handling:**
   - Speeches and battle intros: press `A×6`.
   - After an item, a nurse heal, or a repeating dialog: press `B×6`.
9. **Harness warnings:** ignore "coordinates unchanged" and "possible loop" during battle, dialog, menus, and the turn after `run_code`.
10. **`complete_direct_objective`:** call it only from the overworld after the dialog has closed.

---

## Battle rules (each turn is one `press_buttons` with ≤5 buttons)

### Wild battles in caves: run (verified about 8 times)

Running is the current flow:
- **Turn 1:** `A` to clear "Wild X appeared!".
  - At step 2855, `A,DOWN,RIGHT,A` did not run, because the intro text ate the inputs.
- **Turn 2:** `DOWN, RIGHT, A` selects RUN.
- **Turn 3:** `A` closes "Got away safely!".

**Hypothesis to test once to save a turn:**
- Turn 1: `A, A` (expect the menu showing FIGHT).
- Turn 2: `DOWN, RIGHT, A, A` (expect the overworld).
- If this works, store it as "verified" and use it from then on.

**Exception:** fight instead of running if Wartortle is above 60 HP and you want XP, or to catch a useful Pokémon such as Geodude or Machop if you have POKé BALLs.

### Trainer battles

**Checking the move cursor:**
- Use one `A` on FIGHT to open the move menu, and read where the cursor is.
- At step 2879 it was on **TACKLE**, not BITE, and `DOWN` moved it to BITE.
- The cursor remembers the last move used **only within a battle**, so check it at the first FIGHT of every battle.

**Which move:**
- BITE is the default.
- Use BUBBLEBEAM or WATER GUN for Rock, Ground and Fire types (Geodude, Onix, Cubone).
- **Disabled move:** if text says a move is disabled, open FIGHT, move UP/DOWN to another attack, then press `A`. This worked against Slowpoke at step 2881.

**Pacing:**
- After an enemy faints, press `A×5`.
- At the end-of-battle trainer text, press `B×4`.
- Then apply Rule #0.3 (rerun the planner).

### HP thresholds (Wartortle max HP 88)

- **Normal foe:** heal below 25 HP.
- **Grass foe, or you are SEEDED or POISONED:** heal below 40 HP.
- **Electric foe or a boss's last Pokémon:** heal below 55 HP.
- **Confused:** heal below 35 HP.
- Don't switch to Weedle or PARAS; they are too weak.

**Using a POTION in battle (hypothesis):**
- ITEM is right of FIGHT: `RIGHT, A` → POTION → `A` → Wartortle.
- Store the verified buttons once you have tried it.

### Battle prompts

- **"Will you switch?":** `DOWN, A` means NO (verified).
- **Move-learn prompt:** never forget BITE, WATER GUN or BUBBLEBEAM.

---

## Verified mechanics

**Cut trees regrow:**
- Expect every `t` tile to be back each time you re-enter a map.

**Cerulean City is split by a CUT tree at (19,28).**

**START menu and party-list cursors:**
- Both remember their last position.
- Press `START` alone first and read where the cursor is.
- Party order: Wartortle (1), Weedle (2), PARAS (3).

**CUT, done safely over 3 turns:**
1. Face the `t` tile, then press `START`.
2. Move to POKéMON, press `A`, and stop. Read which Pokémon is highlighted.
3. Move to PARAS, then press `A` (CUT), `A`, `A`.
   - If a stats page opens instead, press `B,B` and go back to step 2.

**Mart:**
- Stand at the counter facing it, then press `A` → BUY.
- On the quantity selector, `UP` increases the count.
- Press `A`, `A`, then YES. Press `B` to leave.

**Dark cave (verified):**
- `get_map_data()` returns the full grid and warps in Rock Tunnel.
- The planner works there and has been reliable on both floors.

**Skills:** don't edit them; edits don't take effect. Navigate with the `run_code` planner plus `press_buttons`.

---

## Navigation planner (it works, including in caves; copy exactly)

### Step A: run the planner with `run_code`

Possible `args`:
- `{"x":X,"y":Y}` gives a path to that target.
- Add `"ignore_objs":True` to treat NPCs and objects as walkable.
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
def bfs(cut):
    def ok(x, y, dx, dy):
        if (x, y) == T or (x, y) in warps: return True
        if (x, y) in objs: return False
        if y < 0 or y >= H or x < 0 or x >= len(g[y]): return False
        c = g[y][x]
        return c in '.~DI' or (cut and c == 't') or (c=='↓' and dy==1) or (c=='←' and dx==-1) or (c=='→' and dx==1)
    prev = {(sx, sy): None}; q = deque([(sx, sy)])
    while q:
        x, y = q.popleft()
        if (x, y) != (sx, sy) and ((x, y) in warps or (x, y) == T): continue
        for b, (dx, dy) in M.items():
            n = (x+dx, y+dy)
            if n not in prev and ok(n[0], n[1], dx, dy):
                prev[n] = ((x, y), b); q.append(n)
    return prev
def path(prev, t):
    if t not in prev: return None
    out = []; n = t
    while prev[n] is not None:
        p, b = prev[n]; out.append(b); n = p
    return out[::-1]
def edges(prev):
    e = {'N':[list(p) for p in prev if p[1]==0], 'S':[list(p) for p in prev if p[1]==H-1],
         'W':[list(p) for p in prev if p[0]==0], 'E':[list(p) for p in prev if p[0]==W-1]}
    return {k: sorted(v)[:6] for k, v in e.items()}
P0 = bfs(False); P1 = bfs(True)
mode = 'normal'; p = None
if T:
    p = path(P0, T)
    if p is None:
        p = path(P1, T); mode = 'needs_cut' if p else 'unreachable'
first_tree = None
if p and mode == 'needs_cut':
    x, y = sx, sy
    for i, b in enumerate(p):
        dx, dy = M[b]; x, y = x+dx, y+dy
        if 0 <= y < H and 0 <= x < len(g[y]) and g[y][x] == 't':
            first_tree = {'walk_first': p[:i], 'then_face': b, 'tree': [x, y]}; break
trees = [[x,y] for y in range(H) for x in range(len(g[y])) if g[y][x]=='t']
result = {'loc': d['location'], 'pos': [sx, sy], 'mode': mode, 'path': p, 'first12': (p or [])[:12],
          'first_tree': first_tree, 'trees': trees[:10],
          'reachable_warps': [[k[0], k[1], warps[k], len(path(P0, k))] for k in warps if k in P0 and k != (sx, sy)],
          'edges': edges(P0), 'edges_if_cut': edges(P1)}
```

### Step B: act on the result (fixed table)

| Planner says | Your next turn |
|---|---|
| `mode` is `normal` | Press `first12` exactly. |
| `mode` is `needs_cut` | Press `walk_first`, then `then_face`, then run the 3-turn CUT procedure. |
| `mode` is `unreachable` | Rerun with `ignore_objs: True`. If that fails, run `{}` and pick from `reachable_warps` or `edges`. |
| `edges` empty but `edges_if_cut` not | Target the `edges_if_cut` tile. |

**Movement rules:**
- **Interrupted by a battle or dialog?** Apply Rule #0.3 and **rerun** the planner. Never resume an old list.
- **Map edges:** path to the edge tile, then press the outward direction 1–2 more times.
- **Doors, stairs and ladders:** target the warp tile itself.
- **Trainers:** they stop you on line of sight. Fight them; the XP and money are useful.

---

## Rock Tunnel procedure

**Known warps (verified):**

| Floor | Warp | Leads to / status |
|---|---|---|
| 1F | (15,3) | North entrance, from Route 10 |
| 1F | (37,3) | B1F at (33,25) (used) |
| 1F | (15,33) | Listed as a Route 10 warp, i.e. the **south exit**. Not reachable directly from the north part of 1F. |
| B1F | (27,3) | Current target, not yet used |

**On arriving at a new floor or position:**
1. Run the planner with `{}`.
2. Next turn, use `process_memory` to add or update the entry `rock_tunnel_ladders`. Record "arrived <floor> at (x,y); reachable warps: …; used: …".
3. Then press the path. That is two non-moving turns, which is allowed.

**Choosing a warp:**
- Always take a reachable warp you have **not** used yet.
- On any 1F visit, if (15,33) or another Route 10 warp **other than** (15,3) appears in `reachable_warps`, go there immediately. That is the exit.
- **Never target a warp the planner did not list as reachable.** Don't speculate about reachability; ask the planner.

**Healing:** if HP drops below 30 with no POTIONs, backtrack to the Rock Tunnel Center.
- It is outside the north entrance, which is the reverse of the used ladders.

---

## Verified locations

### Cerulean City
- **Center:** door at (19,17). Inside, go `UP×4`, then `A×6` and `B×6`.
- **Mart:** door at (25,25). The counter is at (2,5), facing LEFT.
- **East exit:** (39,16), which takes you to Route 9 at (1,9).

### Route 9
- **CUT tree at (5,8):** it regrows.
- **Trainers:** they can poison you.

### Route 10 (north part)
- **Rock Tunnel Center:**
  - Entering puts you at (3,7). Press `UP×4` to reach the nurse, then `A×6`, `B×3`.
  - `DOWN×5` exits to Route 10 at (11,20).
- **Tunnel entrance:** the door at (8,17). From (5,18), press `RIGHT×3, UP` (verified at step 2851).
  - You arrive on 1F at (15,3).
- **Route from the Center:** the planner goes via (6,25) and (5,18).

### Route 5 / Underground Path / Route 6, and Vermilion City
- **Route 5 Underground door:** (17,27). The Underground Path runs up column 5.
- **Vermilion:**
  - **Center:** about (11,3).
  - **Gym door:** (12,19).
  - **Mart:** sells PARLYZ HEAL and SUPER POTION.

---

## Next steps

1. **Finish the B1F trainer (Oddish):** `A` on FIGHT, read the cursor, use BITE.
   - Then press `A×5` and `B×4`.
2. **Rerun the planner to (27,3)** (Rule #0.3), and press `first12`.
   - Repeat after each interruption until you take the warp.
3. **On the new floor:** run `{}`, store it in memory, and follow the warp-choice rules until the Route 10 south exit appears.
4. **Route 10 south → Lavender Town:** heal and store the Center coordinates.
   - Also buy POTIONs and 1–2 ANTIDOTEs.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store next:**
  - `rock_tunnel_ladders` (every floor),
  - the faster wild-run sequence, if verified,
  - Thunder Badge yes or no,
  - field and battle POTION buttons,
  - Lavender Center coordinates.
- **When stuck:** after 3 failures, switch to a different **concrete action**, never more thinking.
- **If no milestone comes within about 300 steps,** call `read_guide` once.

---

*This block is updated over time by the evolution loop.*
