# Strategic Guidance (v35)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, usually `press_buttons` or `run_code`. That call must move you toward the next milestone.

**Progress so far:**
- **Badges:** Boulder (step 464) and Cascade (~1958).
- **Key items:** S.S. TICKET (~1781) and HM01 CUT (~2273).
- **Thunder Badge:** assumed won at ~2551 but **not verified**.
  - Next time you open START anyway, check TRAINER CARD and store "verified: Thunder Badge yes/no".
- **Since step 2700:**
  - You crossed Cerulean → Route 9 → Route 10.
  - You healed at the Rock Tunnel Pokémon Center (step 2754).
  - You beat a JR.TRAINER on Route 10 who had Pikachu and Clefairy.
  - You entered Rock Tunnel 1F at (15,3).
- **Now (step 2800):** you are on Rock Tunnel 1F at (20,8), in battle against a PokeManiac's Slowpoke (43/78).
  - Wartortle is at 46/85 and **confused**.
  - You were heading for the ladder at (37,3), which leads to B1F.

**Current milestone:** Rock Tunnel (1F ↔ B1F) → south exit → Route 10 south → Lavender Town.

---

## Rule #0: one line, then one tool call (the most important rule)

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons> → expect <change>.`
   - Use 25 words or fewer, then make **exactly one** real tool call.
   - Never write the call out as text inside your reasoning.
2. **Malformed `tool_calls` are still happening.** They occurred at steps 2758, 2759, 2775, 2796 and 2800, and there were 15+ in the 50 steps before that.
   - **Overworld cause:** tracing grid rows or columns by hand. At steps 2759 and 2775 you were "checking whether (9,19) can be reached" and "confirming the south exit".
     - **Banned:** reading map rows, counting tiles, guessing what a warp leads to, and doubting the planner.
     - Just run the planner (Step A).
   - **Battle cause (2796, 2800):** these came during long confusion and status loops.
     - In battle, every turn is **one `press_buttons` with ≤4 buttons**, normally `A, A, A` or `B, A, A`.
     - Never reason about what happened over several turns. Read the current HP numbers and press buttons.
3. **Turn after `run_code`:** it is always `press_buttons`. Copy the first ≤12 moves from the planner output exactly.
4. **No three non-moving turns in a row on the overworld.** After two `run_code` turns, the third turn must press buttons.
5. **Trust the state text** over the screenshot. The screenshot lags, and the cave is dark on screen.
6. **Dialog handling:**
   - Speeches and battle intros: press `A×6`.
   - After an item, a nurse heal, or a repeating dialog: press `B×6`.
7. **Harness warnings:** ignore "coordinates unchanged" and "possible loop" during battle, dialog, menus, shops, and the turn after `run_code`.
8. **`complete_direct_objective`:** call it only from the overworld after the dialog has closed. This worked at step 2756.

---

## Verified mechanics

**Cut trees regrow (verified twice):**
- Expect every `t` tile to be back each time you re-enter a map.

**Cerulean City is split by a CUT tree at (19,28):**
- It separates the Center and Mart area from the south row and the east exit.

**START menu and party-list cursors:**
- Both remember their last position, and the party list wraps around.
- Press `START` alone first and read where the cursor is.
- Party order: Wartortle (slot 1), Weedle (slot 2), PARAS (slot 3).

**CUT, done safely over 3 turns:**
1. Stand next to the `t` tile and face it, which doesn't move you. Then press `START`.
2. Move the cursor to POKéMON, press `A`, and **stop**. Read which Pokémon is highlighted.
3. Move to PARAS, then press `A` (CUT is the first option), `A`, `A`, and walk through.
   - If a stats page opens instead, press `B,B` and go back to step 2.

**Mart:**
1. Stand at the counter (2,5) facing LEFT, then press `A` → BUY → `A`.
2. `DOWN` moves to POTION. On the quantity selector, `UP` increases the count.
3. Press `A`, `A`, then `A` on YES. To leave, press `B` until the menu closes.

**Overworld poison:**
- It drains HP while you walk. Heal it sooner rather than later.
- Buy 1–2 ANTIDOTE at the next Mart.

**Hypothesis to test once (field item use):**
- `START` → ITEM → POTION → `A` → choose Wartortle.
- Store "verified" if HP rises.

**Dark cave (verified at step 2777):**
- `get_map_data()` still returns the full grid and warps inside Rock Tunnel even though the screen is dark.
- The planner works there. Store this in memory as verified.

**Battle prompts:**
- **"Will you switch?":** `DOWN, A` means NO (verified many times).
- **Move-learn prompt:** never forget BITE, WATER GUN or BUBBLEBEAM.
- **RUN:** `DOWN, RIGHT, A` (verified).
- **Move menu cursor:** it remembers the last move used. `FIGHT` then `A` repeats that move.

**Skills:** don't edit them; edits don't take effect (verified 3+ times). Navigate with the `run_code` planner plus `press_buttons`.

---

## Navigation planner (unchanged; it works, including in caves)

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
| `mode` is `needs_cut` | Press `walk_first` (≤12 moves), then `then_face`, then run the 3-turn CUT procedure. |
| `mode` is `unreachable` | Rerun with `ignore_objs: True`. If that also fails, run `{}` and pick a tile from `edges`, `edges_if_cut` or `reachable_warps`. |
| `edges` empty but `edges_if_cut` not | Target the `edges_if_cut` tile. |

**Movement rules:**
- **Interrupted by a battle or dialog?** Finish it, then **rerun** the planner.
  - Never resume an old list. At step 2773 an old list happened to work, but don't rely on that.
- **Map edges:** path to the edge tile, then press the outward direction 1–2 more times.
- **Doors, stairs and ladders:** target the warp tile itself.
- **Trainers:** they stop you on line of sight. Fight them; the XP and money are useful.

### Multi-floor caves (Rock Tunnel)

- **On entering each floor**, run `{}` once.
  - Immediately store in memory: the floor name, your entry coordinates, and every `reachable_warps` entry (coordinates → destination).
  - **This is mandatory.** Cave floors loop back on themselves, and without notes you will revisit ladders blindly.
- **Choosing a ladder:** take the one you have **not** used yet. Track used ladders in a memory entry such as `rock_tunnel_ladders`.
- **Exit 1F to Route 10:** if `reachable_warps` on 1F lists a Route 10 warp **other than** the one you entered by (near (15,3)), that is the south exit. Go there.
- **Never ask the planner for a warp that it did not list as reachable.** Use only listed warps.

---

## Battle rules

**Moves:**
- BITE is the default.
- BUBBLEBEAM is for Rock, Ground and Fire types. It worked very well on Cubone (about 18–20 damage per hit).
- `FIGHT` then `A` repeats the last move, because the cursor remembers it.
- **Disabled move:** if text says a move is disabled, open FIGHT, move UP/DOWN to the other attack, then press `A`.

**HP thresholds (Wartortle max HP 85):**
- **Normal foe:** heal below 25 HP.
- **Grass foe, or you are SEEDED or POISONED:** heal below 40 HP.
- **Electric foe or a boss's last Pokémon:** heal below 55 HP.
- **Confused:** heal below 35 HP, because self-hits cost about 7 HP each.
  - Otherwise just keep attacking; confusion wears off in a few turns.
  - Don't switch to Weedle or PARAS; they are too weak.
- **Using a POTION in battle:** select ITEM, which is right of FIGHT in the menu (`RIGHT, A`?). Treat this as a hypothesis, then choose POTION → Wartortle and store the verified buttons.

**Pacing:**
- After an enemy faints, press `A×5`. For trainer intros, press `A×6`.
- In battle, one short button list per turn. Don't explain the battle history.

**Team note:** Wartortle carries the team.
- Rock Tunnel has wild Pokémon (Geodude, Machop and others).
- If a wild one appears while Wartortle is healthy and you have POKé BALLs, consider catching one as a second attacker, and store it in memory.

---

## Verified locations

### Cerulean City
- **Pokémon Center:** door at (19,17). Inside, go `UP×4`, then press `A×6` and `B×6`.
- **Mart:** door at (25,25). The counter is at (2,5), facing LEFT.
- **CUT tree at (19,28):** it regrows.
- **East exit:** (39,16), which takes you to Route 9 at (1,9).

### Route 9
- **CUT tree at (5,8):** it regrows.
- **Trainers:** they can poison you.

### Route 10 (north part)
- **Rock Tunnel Pokémon Center:**
  - Entering puts you at (3,7) inside. Press `UP×4` to reach the nurse at (3,3), then `A×6`, `B×3`.
  - `DOWN×5` exits to Route 10 at (11,20).
- **Rock Tunnel entrance:** about (8,17). You arrive in RockTunnel1F at (15,3).
  - The planner route from (11,20) goes via (6,25) and (5,18), because trees block the direct route.
- **Trainer:** a JR.TRAINER near (6,25) with Pikachu and Clefairy (already beaten).

### Rock Tunnel 1F
- **Entry from the north:** (15,3).
- **Ladder to B1F:** (37,3), listed by the planner.
- **PokeManiac near (20,8):** Cubone and Slowpoke. Slowpoke uses DISABLE and CONFUSION.

### Route 5 / Underground Path / Route 6, and Vermilion City
- **Route 5 Underground door:** (17,27). The Underground Path north–south runs up column 5.
- **Vermilion:**
  - **Center:** about (11,3).
  - **Gym door:** (12,19).
  - **Mart:** sells PARLYZ HEAL and SUPER POTION.

---

## Next steps

1. **Finish the Slowpoke battle:** `A` to clear the text, then `FIGHT`, `A` (BITE). Use a POTION if HP drops below 35.
2. **After the battle:** rerun the planner to (37,3), go down to B1F, and on B1F run `{}`, then store the floor's warps.
3. **Through the tunnel:** alternate floors via unused ladders until a 1F warp leads to Route 10 at the south end.
   - If HP drops below 30 with no POTIONs, go back to the Center. It is just outside the north entrance.
4. **Route 10 south → Lavender Town:** heal there, and store the Center coordinates.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store next:**
  - planner works in a dark cave,
  - Rock Tunnel Center coordinates and exit,
  - every Rock Tunnel ladder,
  - Thunder Badge yes or no,
  - field and battle POTION button sequences,
  - Lavender Center coordinates.
- **When stuck:** after 3 failures, switch to a different **concrete action**, never more thinking.
- **If no milestone comes within about 300 steps,** call `read_guide` once.

---

*This block is updated over time by the evolution loop.*
