# Strategic Guidance (v38)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, usually `press_buttons` or `run_code`. That call must move you toward the next milestone.

**Progress so far:**
- **Badges:** Boulder (step 464) and Cascade (~1958).
- **Key items:** S.S. TICKET (~1781) and HM01 CUT (~2273).
- **Thunder Badge:** assumed won at ~2551 but **not verified**.
  - Next time you open START anyway, check TRAINER CARD and store "verified: Thunder Badge yes/no".
- **Steps 3051–3100 (recovery, mostly good):**
  - Paras survived at 3 HP and walked to the Rock Tunnel Center. The party was fully healed by step 3060 with no whiteout.
  - You re-entered the tunnel at 3065 and followed the warp chain 1F → B1F → 1F west in about 35 steps.
  - You ran from 5 wild battles cleanly, 3 turns each.
  - At step 3100 you were on 1F west at about (8,12), walking to warp (17,11) with Wartortle at 88/88.
- **Waste seen in 3051–3100:**
  - **Healing took 7 turns.** `A×6` did not finish the nurse dialog, and `B×6` then cancelled it, so you had to restart.
  - **Long deliberation came back** at steps 3062, 3074, 3075 and 3098. You wondered about Route 10 water, unreachable B1F warps, and (15,33) reachability. This is the exact pattern that caused the earlier malformed tool calls.
  - **Two `run_code` calls in a row** at 3074–3075, because the first call didn't return a path.
  - **`rock_tunnel_ladders` was never stored** in memory, even though the guidance asks for it on every new floor.

**Current milestone:** take 1F west (17,11) → B1F → find the south exit (15,33) → Route 10 south → Lavender Town.

---

## Rule #0: one line, then one tool call (the most important rule)

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons> → expect <change>.`
   - Use **25 words or fewer**, then make **exactly one** real tool call.
   - Long reasoning **is** what produces malformed `tool_calls`.
   - If you notice yourself weighing options, stop. Look up the answer in the **Decision tables** and act.
2. **Banned on the overworld:**
   - counting tiles or reading map rows,
   - checking trainer sight lines,
   - re-deriving an old path,
   - guessing where a warp leads,
   - wondering whether some far warp is reachable,
   - debating "heal vs. push" (the HP table decides it).
   - The planner answers reachability, so ask it. Never reason about it.
3. **Fixed post-battle rule.** The first overworld turn after any battle or dialog is `run_code` with the planner, using `args={"x":TX,"y":TY}`.
   - TX,TY is the current target from "Next steps".
   - Your reasoning is literally: `ANALYZE: overworld <pos>, HP <hp>. PLAN: rerun planner to (TX,TY).`
4. **Always pass a target.** Arguments decide what the planner returns:
   - Pass `{"x":TX,"y":TY}` so `first12` comes back in one call.
   - Use `{}` only on arrival at a new floor.
   - The turn after any `run_code` is **always** `press_buttons`: copy the first ≤12 moves exactly.
5. **No two `run_code` calls in a row.** If the result lacks a path, press toward the nearest reachable warp in the result, or rerun only after one press turn.
6. **Copy the planner code exactly; never modify it.**
7. **Trust the state text** (party HP and status, item list, position) over the screenshot.
8. **Dialog handling:**
   - Speeches and battle intros: press `A×6`.
   - After an item: press `B×6`.
   - **Nurse:** see the Pokémon Center procedure below. Never press B at a nurse until the HP shows full.
9. **Harness warnings:** ignore "coordinates unchanged" and "possible loop" during battle, dialog, menus, and the turn after `run_code`.
10. **`complete_direct_objective`:** call it only from the overworld after the dialog has closed.

---

## Decision tables (look them up; don't deliberate)

### A. Overworld health check (every time a battle ends)

Read Wartortle's HP and status from the state text, and check the item list for POTION.

| Situation | Action, with no debate |
|---|---|
| HP ≥ threshold (table D) and status is OK | Continue to the target. |
| HP < threshold, or PAR or PSN, and a POTION or the right cure is in the bag | Use it from START → ITEM this turn. Store the verified buttons. |
| HP < threshold or PAR, and no item | Go to the Rock Tunnel Center now: reverse the warp chain, out of 1F (15,3). |
| Wartortle fainted | Paras leads; run from everything and walk to the Center. A whiteout is acceptable. |

- Never fight a Hiker while PARALYZED or below 50 HP.

### B. Whiteout ("RED blacked out!")

1. Press `A×6`, then `B×4`. Check the location; it is expected to be the Rock Tunnel Center.
2. Store "verified: whiteout → <location>, money <x>".
3. Re-cross the tunnel via the warp chain, with Wartortle leading.

### C. Party order

- Wartortle must be in **slot 1** whenever it has HP. Weedle can't escape and dies.
- If Wartortle fainted, Paras leads over Weedle.
- To swap: START → POKéMON → select → SWITCH. This is a hypothesis; verify it and store the buttons.

---

## Pokémon Center procedure (verified at steps 3053–3061)

1. **Enter and reach the nurse:** you arrive at (3,7). Press `UP×4` to reach (3,3), facing the nurse.
2. **Talk:** press `A×4` and read the state.
3. **Repeat until healed:** keep pressing `A×4` until the dialog text says "We hope to see you again" **and** the party HP is at max.
4. **Leave:** only then press `B×2`, then `DOWN×5` to exit to Route 10 at (11,20).
5. **Why:** pressing B early cancels the heal. That happened at step 3055.

---

## Battle rules (each turn is one `press_buttons` with ≤5 buttons)

### Wild battles in caves: run

- **Turn 1:** `A` to clear "Wild X appeared!".
- **Turn 2:** `DOWN, RIGHT, A` selects RUN.
- **Turn 3:** `A` closes the text.
- **Verified:** this worked 5 out of 5 times with Wartortle leading.
- **Optional one-time test to save a turn:** on turn 1 press `A, DOWN, RIGHT, A`.
  - If the state shows you escaped, store "verified: run in 2 turns".
  - If not, go back to the 3-turn pattern for good.
- **"Can't escape!":**
  - Press `A` to clear the text.
  - The cursor stays on RUN, so press `A` to retry. Never FIGHT with Weedle.
- **"Use next POKéMON?":** `DOWN, A` means NO. If that fails, press `A` on Paras.
- **Exception:** fight only if Wartortle is above 60 HP, not paralyzed, and the foe blocks a corridor.

### Trainer battles

**Checking the move cursor:** use one `A` on FIGHT, then read the cursor. It resets each battle.

**Which move:**
- BITE is the default.
- **Use BUBBLEBEAM on Geodude, Onix, Cubone, Graveler and Fire types.** It one-shot Cubone at step 2952.

**Hiker Geodude and Graveler can SELFDESTRUCT** (it fainted Wartortle at about step 2960):
- Use BUBBLEBEAM on turn 1.
- Only engage with Wartortle ≥ 50 HP.

**Disabled move:** pick another attack with UP/DOWN, then press `A`.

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

**Cut trees regrow:** every `t` tile is back each time you re-enter a map.

**Cerulean City is split by a CUT tree at (19,28).**

**Route 10 south is not walkable from the north part:** water blocks it at rows 46–47. Rock Tunnel is required, so don't re-check this.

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

**Planner limits:** it ignores trainer sight lines. Trainer interruptions are expected; fight, then rerun the planner.

**Skills:** don't edit them. Navigate with the `run_code` planner plus `press_buttons`.

---

## Navigation planner (works in caves; copy exactly)

### Step A: run the planner with `run_code`

Possible `args`:
- `{"x":X,"y":Y}` gives a path to that target. This is the default.
- Add `"ignore_objs":True` to treat NPCs and objects as walkable.
- `{}` lists the reachable warps and edges. Use it only on arrival at a new floor.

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
| `mode` is `unreachable` | Next turn, **press toward the closest entry in `reachable_warps`** (one manual step is fine), then rerun the planner targeting that warp. |
| `edges` empty but `edges_if_cut` not | Target the `edges_if_cut` tile. |
| No target was given (`{}`) | Pick the nearest **unused** warp from `reachable_warps`, then rerun with that target **after one `process_memory` turn** (memory counts as the in-between turn only for floor arrival). |

**Movement rules:**
- **Interrupted?** Apply Rule #0.3 and rerun the planner. Never resume an old list.
- **Map edges:** path to the edge tile, then press the outward direction 1–2 more times.
- **Doors, stairs and ladders:** target the warp tile itself.

---

## Rock Tunnel procedure

**Known warp chain (verified, in travel order):**

| # | Floor | Warp | Leads to / status |
|---|---|---|---|
| 1 | Route 10 | Door (8,17) | 1F at (15,3). From (5,18), press `RIGHT×3, UP`. |
| 2 | 1F | (37,3) | B1F at (33,25). From 1F (15,3), about 3 press turns. |
| 3 | B1F | (27,3) | 1F at (5,3), the west section. It is the only warp reachable from B1F (33,25), with a path of about 70. |
| 4 | 1F west | (17,11) | B1F, at an unknown arrival point. **Taking it now (step 3100).** |
| 5 | 1F | (15,33) | Route 10, the **south exit**. Expected in a later 1F section. |

**Facts already checked (don't re-check them):**
- B1F warps (23,11) and (3,3) are **not reachable** from the (33,25) section. They are probably reached via row 4.
- (15,33) is not reachable from 1F west.

**Trainers on the route:**
- **B1F:** the Hiker at (30,10) is beaten. A Super Nerd near (26,30) did not engage.
- **1F west:** Hikers at (7,5), (5,16) and (17,15). Use BUBBLEBEAM on turn 1 against Geodude.

**On arriving at a new floor (mandatory, 3 turns):**
1. Run the planner with `{}`.
2. Use `process_memory` to update `rock_tunnel_ladders`: "arrived <floor> at (x,y); reachable: …; used: …".
3. Press toward the chosen unused warp: run the targeted planner, then press.

**Choosing a warp:**
- Take a reachable warp you **have not used**.
- If (15,33) or any Route 10 warp other than (15,3) appears, go there immediately.
- Never target a warp the planner didn't list.

**Re-entry after a heal or whiteout:** follow rows 1→4. This was verified at about 35 steps, including runs from wild battles.

---

## Verified locations

### Cerulean City
- **Center:** door at (19,17). Use the Center procedure.
- **Mart:** door at (25,25). The counter is at (2,5), facing LEFT.
- **East exit:** (39,16), which takes you to Route 9 at (1,9).

### Route 9
- **CUT tree at (5,8):** it regrows.
- **Trainers:** they can poison you.

### Route 10 (north part)
- **Rock Tunnel Center:** the door is at about (11,19). Inside you arrive at (3,7), and the nurse is reached at (3,3). Exiting puts you at (11,20).
- **Tunnel entrance:** the door at (8,17).

### Vermilion City
- **Center:** about (11,3).
- **Gym door:** (12,19).
- **Mart:** sells PARLYZ HEAL and SUPER POTION.

---

## Next steps

1. **Take 1F west (17,11) → B1F.** On arrival, follow the 3-turn arrival procedure and store memory.
2. **On that B1F section,** take unused warps (likely (23,11) or (3,3)) until a 1F section shows (15,33). Then target (15,33).
3. **If HP drops below threshold** (table D), reverse the chain to the Center. Don't push on.
4. **Route 10 south → Lavender Town:**
   - Heal and store the Center coordinates.
   - Buy POTIONs ×5 and PARLYZ HEAL ×1–2.
   - Buy REPEL if sold; test whether it stops wild encounters and store the result.
5. **Lavender:** explore, talk to NPCs and find the next objective. A Pokémon Tower or Celadon direction is expected; treat it as a hypothesis.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store now (overdue):**
  - `rock_tunnel_ladders`, with the chain above plus each new floor,
  - "verified: nurse needs A until 'hope to see you again'; B early cancels".
- **Store next:**
  - the whiteout destination and money,
  - the party-swap buttons,
  - the field POTION buttons,
  - Thunder Badge yes or no,
  - Lavender Center coordinates,
  - the 2-turn run test result.
- **When stuck:** after 3 failures, switch to a different **concrete action**, never more thinking.
- **If no milestone comes within about 300 more steps** (around step 3400), call `read_guide` once.

---

*This block is updated over time by the evolution loop.*
