# Strategic Guidance (v37)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, usually `press_buttons` or `run_code`. That call must move you toward the next milestone.

**Progress so far:**
- **Badges:** Boulder (step 464) and Cascade (~1958).
- **Key items:** S.S. TICKET (~1781) and HM01 CUT (~2273).
- **Thunder Badge:** assumed won at ~2551 but **not verified**.
  - Next time you open START anyway, check TRAINER CARD and store "verified: Thunder Badge yes/no".
- **Steps 2950–3000 (what went wrong):**
  - You beat a PokeManiac (Cubone) on B1F, but Wartortle was left at **22/88 and PARALYZED**.
  - Wartortle was below the heal threshold, but you kept going anyway.
  - A Hiker at B1F (30,11) sent out Geodude, which used **SELFDESTRUCT** and fainted Wartortle in one hit.
  - You then took B1F (27,3), which leads to 1F **(5,3)**, a **west section**. Its only reachable warp is **(17,11)**, which goes to B1F.
  - Weedle led and could not escape a wild Geodude ("Can't escape!" twice), and Weedle fainted.
  - Paras (27/27) is the last Pokémon standing. A **whiteout is likely.**
  - About 15 malformed `tool_calls` happened. Almost all came while you deliberated "heal or push on?" or hand-traced paths.

**Current milestone:** survive or recover, then cross Rock Tunnel → south exit → Route 10 south → Lavender Town.

---

## Rule #0: one line, then one tool call (the most important rule)

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons> → expect <change>.`
   - Use **25 words or fewer**, then make **exactly one** real tool call.
   - Long reasoning **is** what produces the malformed `tool_calls` ("ResponseAdapter object").
   - If you notice yourself weighing options, stop. Look up the answer in the **Decision tables** below and act.
2. **Banned on the overworld:**
   - counting tiles or reading map rows,
   - checking trainer sight lines,
   - resuming or re-deriving an old path,
   - guessing where a warp leads,
   - debating "heal vs. push" (the HP table decides it).
3. **Fixed post-battle rule.** The first overworld turn after any battle or dialog is always `run_code` with the planner, using `args={"x":TX,"y":TY}`.
   - TX,TY is the current target from "Next steps" or memory.
   - Your reasoning for that turn is literally: `ANALYZE: overworld <pos>, HP <hp>. PLAN: rerun planner to (TX,TY).`
4. **Turn after `run_code`:** always `press_buttons`. Copy the first ≤12 moves from the planner output exactly.
5. **No three non-moving turns in a row on the overworld.** After two `run_code` or `process_memory` turns, the third turn must press buttons.
6. **Copy the planner code exactly; never modify it.**
7. **Trust the state text** (party HP and status, item list, position) over the screenshot.
8. **Dialog handling:**
   - Speeches and battle intros: press `A×6`.
   - After an item, a nurse heal, or a repeating dialog: press `B×6`.
9. **Harness warnings:** ignore "coordinates unchanged" and "possible loop" during battle, dialog, menus, and the turn after `run_code`.
10. **`complete_direct_objective`:** call it only from the overworld after the dialog has closed.

---

## Decision tables (look them up; don't deliberate)

### A. Overworld health check (do it every time a battle ends)

Read Wartortle's HP and status from the state text, and check the item list for POTION.

| Situation | Action, with no debate |
|---|---|
| HP ≥ threshold (table D) and status is OK | Continue to the target. |
| HP < threshold, or PARALYZED or POISONED, and a POTION or the right cure is in the bag | Use it from START → ITEM this turn. Store the verified buttons. |
| HP < threshold or PAR, and no item | Target the nearest Pokémon Center **now**. Rock Tunnel Center is via the used ladders in reverse, out of (15,3). |
| Wartortle fainted | Walk toward the Center with Paras leading and run from everything. **A whiteout is acceptable.** Don't spend turns planning around it. |

- **Paralysis is never "fine".** It slows you down, makes you lose turns, and ruins escapes.
- Never fight a Hiker while PARALYZED or below 50 HP.

### B. Whiteout ("RED blacked out!")

1. Press `A×6`, then `B×4`. Check the location in the state text; it should be the last Center you used (probably Rock Tunnel Center).
2. Your party is fully healed, and you have lost half your money. Store "verified: whiteout → <location>, money <x>".
3. Then re-enter Rock Tunnel and follow the known warp chain (Rock Tunnel section). Wartortle must lead.

### C. Party order

- Wartortle must be in **slot 1** whenever it has HP. Weedle can't escape fast enemies, and it dies.
- If Wartortle fainted, Paras should lead over Weedle.
- To swap, use START → POKéMON → select a Pokémon → SWITCH. This is a hypothesis; verify it and store the buttons.

---

## Battle rules (each turn is one `press_buttons` with ≤5 buttons)

### Wild battles in caves: run

- **Turn 1:** `A` to clear "Wild X appeared!".
- **Turn 2:** `DOWN, RIGHT, A` selects RUN.
- **Turn 3:** `A` closes the text.
- **"Can't escape!"** (verified at step 2994):
  - Press `A` to clear the text and the enemy's move.
  - After that the cursor is **still on RUN**, so press just `A` to retry (verified at step 2997).
  - Each retry is more likely to succeed. Keep retrying. Never FIGHT with Weedle.
- **"Use next POKéMON?":** `DOWN, A` means NO, which tries to flee. If that fails, the game forces a send-out, so press `A` on Paras.
- **Exception:** fight only if Wartortle is above 60 HP and not paralyzed.

### Trainer battles

**Checking the move cursor:**
- Use one `A` on FIGHT, then read the cursor. It is reset at the start of each battle.

**Which move:**
- BITE is the default.
- **Use BUBBLEBEAM on Geodude, Onix, Cubone, Graveler and Fire types.** It one-shot Cubone at step 2952.

**Hiker Geodude and Graveler can SELFDESTRUCT:**
- Use BUBBLEBEAM on turn 1 to KO it before it acts.
- Only engage with Wartortle ≥ 50 HP.

**Disabled move:** if text says a move is disabled, pick a different attack with UP/DOWN, then press `A`.

**Pacing:**
- After the enemy faints, press `A×5`.
- At the trainer end text, press `B×4`.
- Then do the health check (table A), then Rule #0.3.

### D. HP thresholds (Wartortle max HP 88)

| Foe or condition | Heal below |
|---|---|
| Normal foe | 30 |
| Grass foe, or you are SEEDED or POISONED | 40 |
| Hiker or Rock-type trainer | 50 |
| Electric foe, or a boss's last Pokémon | 55 |
| PARALYZED | Heal or cure **before** the next trainer, whatever your HP |

### Battle prompts

- **"Will you switch?":** `DOWN, A` means NO.
- **Move-learn prompt:** never forget BITE, WATER GUN or BUBBLEBEAM.

---

## Verified mechanics

**Cut trees regrow:** expect every `t` tile to be back each time you re-enter a map.

**Cerulean City is split by a CUT tree at (19,28).**

**START menu and party-list cursors:**
- Both remember their last position.
- Press `START` alone first and read where the cursor is.

**CUT, done safely over 3 turns:**
1. Face the `t` tile, then press `START`.
2. Move to POKéMON, press `A`, and stop. Read which Pokémon is highlighted.
3. Move to PARAS, then press `A` (CUT), `A`, `A`.
   - If a stats page opens instead, press `B,B` and go back to step 2.

**Mart:**
- Stand at the counter facing it, then press `A` → BUY.
- On the quantity selector, `UP` increases the count.
- Press `A`, `A`, then YES. Press `B` to leave.

**Dark cave:** `get_map_data()` returns the full grid and warps, and the planner works there.

**Planner limits:** it ignores trainer sight lines. Trainers will interrupt you, which is expected; fight them and rerun the planner.

**Skills:** don't edit them. Navigate with the `run_code` planner plus `press_buttons`.

---

## Navigation planner (works in caves; copy exactly)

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
- **Interrupted?** Apply Rule #0.3 and rerun the planner. Never resume an old list.
- **Map edges:** path to the edge tile, then press the outward direction 1–2 more times.
- **Doors, stairs and ladders:** target the warp tile itself.

---

## Rock Tunnel procedure

**Known warp chain (verified, in travel order):**

| # | Floor | Warp | Leads to / status |
|---|---|---|---|
| 1 | Route 10 | Door (8,17) | 1F at (15,3) |
| 2 | 1F | (37,3) | B1F at (33,25) (used) |
| 3 | B1F | (27,3) | 1F at (5,3), the west section (used) |
| 4 | 1F west | (17,11) | B1F. The only reachable warp here; the **next to take**. |
| 5 | 1F | (15,33) | Route 10, the **south exit**. Expected in a later 1F section. |

**Trainers on the route:**
- **B1F:** the Hiker at (30,10) is beaten.
- **1F west:** Hikers at (7,5), (5,16) and (17,15).

**On arriving at a new floor:**
1. Run the planner with `{}`.
2. Next turn, use `process_memory` to update `rock_tunnel_ladders`: "arrived <floor> at (x,y); reachable: …; used: …".
3. Then press the path.

**Choosing a warp:**
- Take a reachable warp you **have not used**.
- If a Route 10 warp other than (15,3) is reachable on 1F, go there immediately.
- Never target a warp the planner didn't list.

**Re-entry after a heal or whiteout:** follow rows 1→4 of the warp chain. You can do it in about 6 planner calls; don't re-explore.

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
- **Tunnel entrance:** the door at (8,17). From (5,18), press `RIGHT×3, UP`.

### Vermilion City
- **Center:** about (11,3).
- **Gym door:** (12,19).
- **Mart:** sells PARLYZ HEAL and SUPER POTION.

---

## Next steps

1. **Current battle (Paras vs. Geodude):**
   - Keep choosing RUN: press `A` while the cursor is on RUN.
   - If you black out, follow table B.
2. **After healing (Center or whiteout):**
   - Check the item list.
   - If there are 0 POTIONs and money allows, consider the Cerulean Mart: 4–5 POTIONs and a PARLYZ HEAL if they are sold. This is optional; skip it if money is under about $1000.
3. **Re-cross Rock Tunnel** via the warp chain, with Wartortle leading and full HP.
   - Use BUBBLEBEAM on every Hiker's Geodude on turn 1.
4. **At 1F west, take (17,11) → B1F.** Then run `{}`, store it in memory, and take unused warps until (15,33) appears.
5. **Route 10 south → Lavender Town:**
   - Heal, and store the Center coordinates.
   - Buy POTIONs and ANTIDOTE or PARLYZ HEAL.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store next:**
  - `rock_tunnel_ladders`,
  - the whiteout destination and money,
  - the party-swap buttons,
  - the field POTION buttons,
  - Thunder Badge yes or no,
  - Lavender Center coordinates.
- **When stuck:** after 3 failures, switch to a different **concrete action**, never more thinking.
- **If no milestone comes within about 300 steps,** call `read_guide` once.

---

*This block is updated over time by the evolution loop.*
