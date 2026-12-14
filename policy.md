# Strategic Guidance (v34)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, usually `press_buttons` or `run_code`. That call must move you toward the next milestone.

**Progress so far:**
- **Badges:** Boulder (step 464) and Cascade (~1958).
- **Key items:** S.S. TICKET (~1781) and HM01 CUT (~2273).
- **Thunder Badge:** the Surge rematch started at step 2489, and you were back in the overworld by 2551. The badge is **assumed won but not yet verified.**
  - Next time you open START anyway, check TRAINER CARD and store "verified: Thunder Badge yes/no".
  - If you did not win it, use the Surge fallback below.
- **Route 9 so far:** you fought trainers and Wartortle was poisoned. At step 2656 you went back to Cerulean, then healed and bought 5 POTIONs (¥1606 left).
- **Now (step 2700):** you are in Cerulean at (19,27). You just used CUT on the tree at (19,28), south of you. Wartortle is at 85/85.

**Current milestone:** Cerulean east exit → Route 9 east → Route 10 → Rock Tunnel → Lavender Town.

---

## Rule #0: one line, then one tool call (the most important rule)

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons> → expect <change>.`
   - Use 25 words or fewer, then make **exactly one** real tool call.
   - Never write the call out as text inside your reasoning.
2. **Malformed `tool_calls` happened 15+ times in the last 50 steps.** These included steps 2680–2693, where 14 turns were lost at (25,26).
   - **The cause every time:** tracing grid rows or columns by hand, or "debugging" the planner in your reasoning.
   - **Banned:** reading map rows yourself, counting tiles, re-deriving paths, and doubting the planner's code.
   - If the planner output surprises you, follow the fixed recovery table in Step B. Do not analyse it.
3. **Turn after `run_code`:** it is always `press_buttons`. Copy the first ≤12 moves from the planner output exactly.
4. **No three non-moving turns in a row on the overworld.** After two `run_code` turns, the third turn must press buttons. Either follow the planner output, or retrace the last route that worked in reverse.
5. **Trust the state text** over the screenshot. The screenshot lags behind map changes.
6. **Dialog handling:**
   - Speeches and battle intros: press `A×6`.
   - After receiving an item, a nurse heal, or a repeating dialog: press `B×6`.
7. **Harness warnings:** ignore "coordinates unchanged" and "possible loop" during battle, dialog, menus, shops, and the turn after `run_code`.
8. **`complete_direct_objective`:** call it only from the overworld after the dialog has closed.

---

## Verified mechanics

**Cut trees regrow (verified twice):**
- The tree at Route 9 (5,8) came back after you left the map.
- Expect every `t` tile to be back each time you re-enter a map, so plan to CUT again.

**Cerulean City is split by a CUT tree at (19,28):**
- The Mart and Center area (rows ≤27) connects to the south row and the east exit only through that tree.
- The planner returned `None` there because of the tree, not because of a bug.

**START menu cursor:**
- It remembers its last position, so press `START` alone first and read where the cursor is.

**Party-list cursor (verified at step 2696):**
- It also remembers its last position and wraps around.
- `A, DOWN×2` from a remembered PARAS landed on Weedle, and the next `A` opened Weedle's stats.
- Party order: Wartortle (slot 1), Weedle (slot 2), PARAS (slot 3).

**CUT, done safely over 3 turns:**
1. Stand next to the `t` tile. Press the direction of the tree once to face it; you won't move.
   - Then press `START`, and read the cursor.
2. Move the cursor to POKéMON, press `A` to open the party list, and **stop**. Read which Pokémon is highlighted.
3. Move to PARAS (slot 3), then press `A` (submenu; CUT is the first option), `A`, `A`, and walk through.
   - If a stats page opens instead, press `B,B` and go back to step 2.

**Mart (verified at the Vermilion and Cerulean Marts):**
1. Stand at the counter (2,5) facing LEFT, then press `A` → BUY → `A`.
2. The list opens on POKé BALL; `DOWN` moves to POTION. On the quantity selector, `UP` increases the count.
3. Press `A`, `A`, then `A` on YES.
4. To leave, press `B` until the menu closes. If QUIT still shows, press `A`.

**Overworld poison:**
- PSN drains HP while you walk: 29→19 over about 40 steps.
- When poisoned, heal sooner. Use a POTION or Center rather than a long walk.
- Buy 1–2 ANTIDOTE at the next Mart if it sells them.

**Hypothesis to test once (field item use):**
- `START` → ITEM → POTION → `A` → choose Wartortle.
- Store "verified" if HP rises. Use this instead of backtracking to a Center when HP is low and you have POTIONs.

**Battle prompts:**
- **"Will you switch?":** `DOWN, A` means NO.
- **Move-learn prompt:** never forget BITE, WATER GUN or BUBBLEBEAM.
- **RUN:** `DOWN, RIGHT, A` (verified).

**Skills:** don't edit them; edits don't take effect (verified 3+ times). Navigate with the `run_code` planner plus `press_buttons`.

---

## Navigation planner (v34 adds automatic CUT-tree routing)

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
    e = {'N':[p for p in prev if p[1]==0], 'S':[p for p in prev if p[1]==H-1],
         'W':[p for p in prev if p[0]==0], 'E':[p for p in prev if p[0]==W-1]}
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
            first_tree = {'walk_first': p[:i], 'then_face': b, 'tree': (x, y)}; break
trees = [(x,y) for y in range(H) for x in range(len(g[y])) if g[y][x]=='t']
result = {'loc': d['location'], 'pos': (sx, sy), 'mode': mode, 'path': p, 'first_tree': first_tree,
          'trees': trees[:10],
          'reachable_warps': [(k, warps[k], len(path(P0, k))) for k in warps if k in P0 and k != (sx, sy)],
          'edges': edges(P0), 'edges_if_cut': edges(P1)}
```

### Step B: act on the result (fixed recovery table)

| Planner says | Your next turn |
|---|---|
| `mode` is `normal` | Press the first ≤12 moves of `path`. |
| `mode` is `needs_cut` | Press `walk_first` (≤12 moves; if it is longer, press 12 and rerun). When `walk_first` is done, press `then_face`, then run the 3-turn CUT procedure. |
| `mode` is `unreachable` | Rerun with `ignore_objs: True`. If that also fails, run `{}` and pick a tile from `edges` or `edges_if_cut`. |
| `edges` empty but `edges_if_cut` not | A tree is in the way. Target the `edges_if_cut` tile; the planner then reports `first_tree`. |

**Movement rules:**
- **Interrupted by a battle or dialog?** Finish it, then **rerun** the planner; don't resume an old list.
- **Map edges:** path to the edge tile, then press the outward direction 1–2 more times.
- **Doors and stairs:** target the warp tile itself.
- **Trainers:** they stop you on line of sight. Fight them; the XP and money are useful.

---

## Battle rules

**Moves:**
- BITE is the default: `FIGHT` → `DOWN, A`.
- Use BUBBLEBEAM or WATER GUN against Rock, Ground and Fire types.
- `A,A` repeats the last move.

**HP thresholds (Wartortle max HP 85):**
- **Normal foe:** heal below 25 HP.
- **Grass foe, or you are SEEDED or POISONED:** heal below 40 HP, and cure poison after the battle.
- **Electric foe or a boss's last Pokémon:** heal below 55 HP and cure PAR immediately.

**Pacing:** after an enemy faints, press `A×5`. Trainer intros: `A×6`.

**Team note:** Wartortle carries the team, and PARAS is needed for CUT. Consider catching one more useful attacker, and store anything you catch in memory.

**Surge fallback (only if the Thunder Badge is not won):**
- **His team:** Voltorb (51 HP), Pikachu (43 HP), Raichu (66 HP; uses Thunder Wave, and Thunderbolt does about 31 damage).
- **"About to use" text:** press `A`, then `DOWN, A` to stay in.
- **Route to him:** gym door (12,19), which you enter at (4,17). Go up column 4 to (4,7), then `UP×5, RIGHT, UP` to reach (5,2).

---

## Verified locations

### Cerulean City
- **Pokémon Center:** door at (19,17); exiting puts you at (19,18). Inside, go `UP×4` from (3,7), then press `A×6` and `B×6`.
- **Mart:** door at (25,25); you exit onto (25,26). The counter is at (2,5), facing LEFT.
- **CUT tree at (19,28):** it separates the Center and Mart area from the south row and the east exit. It regrows.
- **East exit to Route 9:**
  - The edge tile is (39,16), reached via (32,29) → (36,21) → `UP×4, RIGHT×5`.
  - From the Center or Mart, use the planner with `{"x":39,"y":16}`; it handles the tree.
  - You arrive on Route 9 at (1,9).
- **From Route 9 heading west:** you arrive at about (39,16).

### Route 5 / Underground Path / Route 6
- **Route 5 Underground door:** (17,27).
- **UndergroundPathRoute5:** from (4,4), `DOWN×4` exits to Route 5 at (17,28).
- **UndergroundPathNorthSouth:** go up column 5 from the south end (about (2,41)) to the north exit at (5,4).
- **UndergroundPathRoute6:** from (4,4), `DOWN×4` reaches Route 6 (17,14).

### Vermilion City
- **Pokémon Center:** door at about (11,3). Inside, go `UP×4` to the nurse.
- **Mart:** you exit at (23,14). It sells PARLYZ HEAL, SUPER POTION and POTION.
- **Gym:** door at (12,19). The tree at (15,18) may have regrown.
- **North exit:** around x=18.

### Route 9
- **West entry:** (1,9).
- **CUT tree at (5,8):** it regrows, so cut it again every visit.
- **Row 8:** blocked at x=14–19.
- **Trainers:** they can poison you. One near (10,10) had Pidgey and Oddish.

---

## Next steps

1. **Leave Cerulean:** press `A, DOWN×2` to finish the CUT at (19,28). Then plan to `{"x":39,"y":16}` and exit east.
2. **Route 9:** plan toward an `edges['E']` tile. The planner will report `first_tree` at (5,8), so CUT it. Fight the trainers.
   - If HP is low, use a field POTION (test it once) instead of walking back.
3. **Route 10:** find the Pokémon Center near the Rock Tunnel entrance, heal there, and store its coordinates.
4. **Rock Tunnel:** test once whether `get_map_data()` still gives the full grid in the dark, and store the result. Run `{}` on each floor to list its ladders.
5. **Lavender Town:** heal and store the Center coordinates.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store next:**
  - "cut trees regrow",
  - Cerulean (19,28) tree splits the city,
  - party cursor remembers and wraps,
  - Thunder Badge yes or no,
  - field POTION result,
  - Route 10 Center coordinates,
  - Rock Tunnel warps.
- **When stuck:** after 3 failures, switch to a different **concrete action**, never more thinking.
- **If no milestone comes within about 300 steps,** call `read_guide` once.

---

*This block is updated over time by the evolution loop.*
