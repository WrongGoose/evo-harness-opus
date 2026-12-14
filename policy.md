# Strategic Guidance (v39)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, usually `press_buttons` or `run_code`. That call must move you toward the next milestone.

## Progress so far

- **Badges:** Boulder (step 464) and Cascade (~1958).
- **Key items:** S.S. TICKET (~1781) and HM01 CUT (~2273).
- **Thunder Badge:** assumed won at ~2551 but **not verified**. Next time you open START anyway, check TRAINER CARD and store "verified: Thunder Badge yes/no".

**Steps 3151–3200 went well:**
- You beat the B1F Hiker (Geodude, Geodude, Graveler) at (6,11) with BUBBLEBEAM. Each one fell to a single hit.
- You took B1F warp (3,3) and arrived on **1F east at (37,17)**.
- The planner found a path from (37,17) to **(15,33), the south exit. It is reachable.**
- A JR.TRAINER♀ interrupted you at (36,21) with Bellsprout and Clefairy. You won with BITE.
- At step 3200 Wartortle is at **62/91**. Its max HP is now 91.

**Waste seen in 3151–3200:**
- **Step 3171 was a long, deliberating malformed tool call** right after the planner ran ("I'll step around the Hiker..."). The turn after `run_code` is ALWAYS `press_buttons` with `first12`, and nothing else.
- **Battle end took 3 turns.** `B×4` did not close the end/money text, so `A×3` was needed twice. Use `A×6` at trainer end text instead (see Battle rules).
- **The switch prompt took 3 turns** (3188–3190) because `A, B` was tried first. At "Will you switch?" press `DOWN, A` immediately.
- **Attack turns were split** into "clear text" and "select move" turns. Use the combined attack combo below.
- **Arrival memory was skipped again.** `rock_tunnel_ladders` is still probably not stored. Store it right after this battle (see Knowledge management).

**Current milestone:** 1F east → (15,33) south exit → Route 10 south → Lavender Town.

---

## Rule #0: one line, then one tool call (the most important rule)

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons> → expect <change>.`
   - Use **25 words or fewer**, then make **exactly one** real tool call.
   - Long reasoning **is** what produces malformed `tool_calls`. This happened again at step 3171.
   - If you notice yourself weighing options, stop. Look up the answer in the **Decision tables** and act.
2. **Banned on the overworld:**
   - counting tiles, reading map rows, or planning routes "around" NPCs,
   - checking trainer sight lines,
   - re-deriving an old path,
   - guessing where a warp leads,
   - debating "heal vs. push" (table A decides it).
   - The planner answers reachability and routing. It already avoids NPCs.
3. **Fixed post-battle rule.** The first overworld turn after any battle or dialog is `run_code` with the planner, using `args={"x":TX,"y":TY}`.
   - TX,TY is the current target from "Next steps". It is **(15,33)** now.
   - Your reasoning is literally: `ANALYZE: overworld <pos>, HP <hp>. PLAN: rerun planner to (TX,TY).`
4. **The turn after any `run_code` is always `press_buttons`.**
   - Copy `first12` exactly, with no commentary beyond the one line.
5. **No two `run_code` calls in a row.**
6. **Copy the planner code exactly; never modify it.**
7. **Trust the state text** (party HP and status, item list, position) over the screenshot.
8. **Dialog handling:**
   - Speeches, battle intros and trainer end text: press `A×6`.
   - After an item: press `B×6`.
   - **Nurse:** follow the Pokémon Center procedure.
9. **Harness warnings:** ignore "coordinates unchanged" and "possible loop" during battle, dialog, menus, and the turn after `run_code`.
10. **`complete_direct_objective`:** call it only from the overworld after the dialog has closed.

---

## Decision tables (look them up; don't deliberate)

### A. Overworld health check (every time a battle ends)

Read Wartortle's HP and status from the state text, and check the item list for POTION.

| Situation | Action, with no debate |
|---|---|
| HP ≥ threshold (table D) and status is OK | Continue to the target. |
| Below threshold, or PAR or PSN, and a POTION or the right cure is in the bag | Use it from START → ITEM this turn. Store the verified buttons. |
| **On 1F east** (the exit section) and HP ≥ 25 | **Push on to (15,33)** and run from all wild battles. Lavender is past the exit; reversing the chain is longer. |
| HP < 25 or PAR, with no item | Reverse the chain to the Rock Tunnel Center. |
| Wartortle fainted | Paras leads; run from everything and walk to a Center. A whiteout is acceptable. |

- Never fight a Hiker while PARALYZED or below 50 HP.

### B. Whiteout ("RED blacked out!")

1. Press `A×6`, then `B×4`. Check the location.
2. Store "verified: whiteout → <location>, money <x>".
3. Re-cross the tunnel via the warp chain, with Wartortle leading.

### C. Party order

- Wartortle must be in **slot 1** whenever it has HP. Weedle can't escape.
- If Wartortle fainted, Paras leads over Weedle.
- To swap: START → POKéMON → select → SWITCH. This is a hypothesis; verify it and store the buttons.

### D. HP thresholds (Wartortle max HP 91)

| Foe or condition | Heal below |
|---|---|
| Normal foe | 30 |
| Grass foe, or you are SEEDED or POISONED | 40 |
| Hiker or Rock-type trainer | 50 |
| Electric foe, or a boss's last Pokémon | 55 |
| PARALYZED | Heal or cure **before** the next trainer, whatever your HP |

---

## Pokémon Center procedure (verified at steps 3053–3061)

1. **Enter and reach the nurse:** you arrive at the door tile. Walk up until you face the nurse; at the Rock Tunnel Center that is `UP×4` from (3,7).
2. **Talk:** press `A×4` and read the state.
3. **Repeat until healed:** keep pressing `A×4` until the text says "We hope to see you again" **and** the party HP is at max.
4. **Leave:** only then press `B×2` and walk out.
5. **Why:** pressing B early cancels the heal.

---

## Battle rules (each turn is one `press_buttons` with ≤6 buttons)

### Wild battles in caves: run

- **Turn 1:** `A` to clear "Wild X appeared!".
- **Turn 2:** `DOWN, RIGHT, A` selects RUN.
- **Turn 3:** `A` closes the text.
- **Verified:** this worked 5 out of 5 times.
- **"Can't escape!":** press `A`, then `A` again (the cursor stays on RUN).
- **"Use next POKéMON?":** `DOWN, A` means NO.

### Trainer battles

**Which move:**
- **BUBBLEBEAM** on Geodude, Graveler, Onix, Cubone and Fire types. It one-shot all three Hiker Pokémon at step 3158–3164.
- **BITE** on everything else, including Grass types like Bellsprout (water is resisted) and Clefairy.
- The move cursor **is remembered within a battle** (verified at 3164). Read it once with `A` on FIGHT at the start of each battle.

**Attack combo (use it to save turns):**
- If the foe is still up and you want the **same move as last turn**, press `A,A,A,A` in one turn. This clears the leftover text, then FIGHT, then the move.
- Test it once and store "verified: A×4 repeats attack" or "failed".
- **Don't** use the combo when the foe is about to faint. Extra A presses could hit YES on "Will you switch?".

**"Will you switch?" / "about to use X":** press `DOWN, A` (NO) **as the first and only action**. Don't try `A, B`.

**Sleep (SING and similar):** press `A×3` per turn until "woke up", then use the attack combo.

**Hikers' Geodude and Graveler can SELFDESTRUCT:** use BUBBLEBEAM on turn 1, and only with Wartortle ≥ 50 HP.

**Disabled move:** pick another attack with UP/DOWN, then press `A`.

**Pacing after a battle:**
1. When the foe faints, press `A×5`.
2. At the trainer end or money text, press **`A×6`** (`B×4` failed to close it at step 3167).
3. Do the health check (table A).
4. Apply Rule #0.3.

**Move-learn prompt:** never forget BITE, WATER GUN or BUBBLEBEAM.

---

## Verified mechanics

**Cut trees regrow:** every `t` tile is back each time you re-enter a map.

**Cerulean City is split by a CUT tree at (19,28).**

**Route 10 north/south split:** water blocks Route 10 at rows 46–47, so Rock Tunnel is required.

**START menu and party-list cursors** remember their last position. Press `START` alone first and read the cursor.

**CUT, done safely over 3 turns:**
1. Face the `t` tile, then press `START`.
2. Go to POKéMON, press `A`, and read which Pokémon is highlighted.
3. Move to PARAS, then press `A` (CUT), `A`, `A`.

**Mart:**
- Face the counter and press `A` → BUY.
- `UP` raises the quantity.
- Press `A`, `A`, then YES. Press `B` to leave.

**Dark cave:** the planner works there.

**Planner limits:** it ignores trainer sight lines, so trainer interruptions are expected. Fight, then rerun the planner.

**Skills:** don't edit them.

---

## Navigation planner (works in caves; copy exactly)

### Step A: run the planner with `run_code`

Possible `args`:
- `{"x":X,"y":Y}` is the default.
- Add `"ignore_objs":True` to treat NPCs as walkable.
- `{}` lists reachable warps and edges. Use it only on a new floor with no known target.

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
| `mode` is `needs_cut` | Press `walk_first`, then `then_face`, then run the CUT procedure. |
| `mode` is `unreachable` | Press toward the closest entry in `reachable_warps`, then rerun the planner targeting that warp. |
| `edges` is empty but `edges_if_cut` is not | Target the `edges_if_cut` tile. |
| No target was given (`{}`) | Pick the nearest **unused** warp, store memory, then run the targeted planner. |

**Movement rules:**
- **Interrupted?** Apply Rule #0.3 and rerun the planner. Never resume an old list.
- **Map edges:** path to the edge tile, then press the outward direction 1–2 more times.
- **Doors, stairs and ladders:** target the warp tile itself.

---

## Rock Tunnel warp chain (verified, in travel order)

| # | Floor | Warp | Leads to |
|---|---|---|---|
| 1 | Route 10 | Door (8,17) | 1F (15,3). From (5,18), press `RIGHT×3, UP`. |
| 2 | 1F | (37,3) | B1F (33,25) |
| 3 | B1F | (27,3) | 1F west (5,3) |
| 4 | 1F west | (17,11) | B1F, west section (Hiker at (6,10) is beaten) |
| 5 | B1F west | (3,3) | **1F east (37,17)** |
| 6 | 1F east | **(15,33)** | Route 10 south. **The planner path exists. Go now.** |

- **Beaten trainers:** B1F Hiker (30,10), B1F Hiker near (6,10), and 1F east JR.TRAINER♀ near (36,21).
- **Re-entry after a heal:** follow rows 1→6.

---

## Verified locations

### Cerulean City
- **Center:** door at (19,17).
- **Mart:** door at (25,25). The counter is at (2,5), facing LEFT.
- **East exit:** (39,16), which takes you to Route 9 at (1,9).

### Route 9
- **CUT tree at (5,8):** it regrows.
- **Trainers:** they can poison you.

### Route 10 (north part)
- **Rock Tunnel Center:** door at about (11,19). The nurse is at (3,3) inside, and exiting puts you at (11,20).
- **Tunnel entrance:** the door at (8,17).

### Vermilion City
- **Center:** about (11,3).
- **Gym door:** (12,19).
- **Mart:** sells PARLYZ HEAL and SUPER POTION.

---

## Next steps

1. **Close the JR.TRAINER♀ end text with `A×6`.**
2. **Store `rock_tunnel_ladders`** (the chain table above) with one `process_memory` turn. It is long overdue.
3. **Run the planner to (15,33),** press `first12`, and repeat after each interruption. Run from all wild battles.
4. **Exit to Route 10 south.** Run the planner `{}` there and head to the south edge or Lavender (going south is the hypothesis).
5. **Lavender Town:**
   - Heal first and store the Center coordinates.
   - Buy POTION ×5 and PARLYZ HEAL ×1–2.
   - Buy REPEL if sold; test it and store the result.
6. **Lavender:** talk to NPCs and find the next objective. The Pokémon Tower or the road west to Celadon are hypotheses.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store now (overdue):**
  - `rock_tunnel_ladders`, with the full chain table,
  - "verified: nurse needs A until 'hope to see you again'; B early cancels",
  - "verified: trainer end text closes with A, not B",
  - "verified: the move cursor persists within a battle".
- **Store next:**
  - the A×4 attack-combo test result,
  - the whiteout destination and money,
  - the party-swap buttons,
  - the field POTION buttons,
  - Thunder Badge yes or no,
  - Lavender Center coordinates.
- **When stuck:** after 3 failures, switch to a different **concrete action**, never more thinking.
- **If no new milestone (Lavender Town) by about step 3450,** call `read_guide` once.

---

*This block is updated over time by the evolution loop.*
