# Strategic Guidance (v41)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **not verified**. Check START → TRAINER CARD at the next Center and store "verified: Thunder Badge yes/no".
- **Key items:** S.S. TICKET (~1781) and HM01 CUT (~2273).
- **Done:**
  - Rock Tunnel is cleared.
  - Lavender Town reached at step 3281, and its Center is stored.
  - Lavender's west exit is (0,7) → LEFT, which leads to Route 8 at (57,8).
- **Steps 3354–3398 on Route 8:** you beat the Super Nerd (Koffing) and the Lass (Pidgey, Rattata, Nidoran♂, Meowth, Pikachu). Wartortle levelled up and its max HP is now **96**.
- **Step 3400:**
  - Position: Route 8 at **(28,6)**.
  - Wartortle: **44/96 and PARALYZED**.
  - Bag: no healing items.
- **Current milestone:** Route 8 → Underground Path entrance (hypothesis: near **(13,3)**) → Route 7 → **Celadon City**.

---

## THE #1 PROBLEM RIGHT NOW: the `goto` skill does NOT exist

- `run_skill goto` returned **"Skill goto not found" 4 times** (steps 3350–3400). `nav2` also does not exist.
- At step 3353 and step 3400 you claimed "goto now shows in the library". **That was false.** You never ran a successful `process_skill add`.
- **Rule:** a skill exists only if its id appears **literally** in the SKILL LIBRARY tree in your prompt, **or** a `process_skill add` result showed `success: true` with that id. Otherwise it does not exist. Do not call it.
- **Rule:** if a tool returns "not found" once, never retry the same call. Fix the cause (add the skill) or use the fallback.

### Fix, in this order

**Turn 1:** make one `process_skill` call. Copy these fields exactly:

| Field | Value |
|---|---|
| `action` | `"add"` |
| `id` | `"goto"` |
| `path` | `"navigation"` |
| `name` | `"goto"` |
| `description` | `"BFS planner; presses up to n moves"` |
| `effectiveness` | `"high"` |
| `importance` | `5` |
| `code` | the planner code below |

**Turn 2:** read RESULTS FROM PREVIOUS STEP.
- If it shows success and an id, use **that exact id** with `run_skill`.
- If it shows a different auto-generated id, use that id instead.

**If the add fails, or `run_skill` then says "not found":** stop trying skills for this milestone. Use the **fallback**:
1. Call `run_code` with the planner code. Set `args` to `{"x":TX,"y":TY,"n":0}`; with `n` set to 0 the code only plans and never tries to press.
2. On the next turn, `press_buttons` with the returned `first12`.
- That is 2 turns per 12 tiles, which is still far better than guessing rows.

**Never** spend a turn counting grid rows (as you did at step 3400). The planner does that.

### Planner code (copy exactly)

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
result = {'loc': d['location'], 'pos': [sx, sy], 'mode': mode, 'first12': (p or [])[:12], 'first_tree': first_tree,
          'reachable_warps': [[k[0], k[1], warps[k], len(path(P0, k))] for k in warps if k in P0 and k != (sx, sy)],
          'edges': edges(P0), 'edges_if_cut': edges(P1)}
n = args.get('n', 12)
if p and mode == 'normal' and n > 0 and 'press_buttons' in tools:
    tools['press_buttons'](buttons=p[:n], reasoning='goto')
    d2 = tools['get_map_data']()
    result['after'] = [d2['player']['x'], d2['player']['y']]
    result['arrived'] = result['after'] == [tx, ty]
```

### Reading the planner result

| Result | Your next turn |
|---|---|
| `arrived` is true | Do what the target needs: enter, step through, or talk. |
| `after` ≠ target, battle or dialog | Handle it, then plan again. |
| `after` ≠ target, overworld | Plan again. |
| `mode` is `needs_cut` | Press `walk_first` + `then_face`, then do the CUT procedure. |
| `mode` is `unreachable` | Target the westernmost `reachable_warps` entry, or a `W` tile from `edges`. |
| Standing on a map edge | Press the outward direction 1–2 times. |

- **`{"n":0}`** plans without moving. Use it on a new map to list its warps.
- **Once it works**, store "verified: goto skill id=<id> works" in memory, and never edit the skill.

---

## Immediate situation (step 3400): PAR, 44 HP, no items

**Decision: push west to Celadon. Do not walk back to Lavender.**
- Lavender is ~30 tiles east. The Underground Path is ~15 tiles west, and it is believed to have no wild Pokémon (a hypothesis).
- On the way:
  - Run from every wild battle. Paralysis may make escapes fail; if so, keep trying.
  - Do **not** walk into the sight line of an unfought trainer if the planner offers a path around it. The planner treats NPC tiles as blocked, but it does not know their sight lines. Accept any battle that happens anyway.
- **If a trainer battle starts:** fight with BITE (or BUBBLEBEAM vs Rock/Ground/Fire).
- **If Wartortle faints:** Paras leads. A whiteout is acceptable; it returns you to Lavender.
- **In Celadon:** heal first, then buy **PARLYZ HEAL ×2 and POTIONs**.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,status,foe HP>. PLAN: <buttons> → expect <change>.` Use 25 words or fewer, then make exactly one tool call.
2. **Banned:**
   - counting tiles or rows,
   - checking sight lines,
   - comparing the screenshot to the state,
   - guessing warp destinations,
   - debating "heal vs. push",
   - retrying a call that returned "not found" or an error, unchanged.
3. **First overworld turn after a battle, dialog or warp:** run the planner (skill or fallback) toward the current target.
4. **Blocked move:** shift one tile perpendicular, then try the outward move again. After 3 failures, run the planner.
5. **Trust the state text** over the screenshot, and **trust tool results over your own beliefs**.
6. **Dialog:**
   - Speeches, battle intros and trainer end text: press `A×6`.
   - After receiving an item: press `B×6`.
7. **Ignore** the "coordinates unchanged" and "possible loop" warnings during battles, dialog and menus.
8. **`complete_direct_objective`:** call it only on the overworld, after the dialog has closed.

---

## Decision tables

### A. Overworld health check (after every battle)

| Situation | Action |
|---|---|
| HP ≥ threshold (table D) and status OK | Continue. |
| Below threshold or PAR/PSN, with an item | START → ITEM, use it, and store the buttons. |
| A Center or exit within ~20 tiles and HP ≥ 20 | Push on and run from wild battles. |
| Below threshold, no item | Go to the nearest Center. Lavender (door (3,5)) is behind you; Celadon is ahead. |
| Wartortle fainted | Paras leads. Run from everything. A whiteout is OK. |

- Never **start** an optional trainer fight below 50 HP or while PAR.

### B. Whiteout
- Press `A×6`, then `B×4`.
- Store "verified: whiteout → <location>".

### C. Party order
- Wartortle goes in slot 1 when it has HP.
- To swap: START → POKéMON → select → SWITCH (hypothesis; verify it and store the buttons).

### D. HP thresholds (Wartortle max 96)

| Foe or condition | Heal below |
|---|---|
| Normal foe | 30 |
| Grass foe, SEEDED or POISONED | 45 |
| Hiker or Rock trainer | 50 |
| Electric foe, a boss's last Pokémon, or a Gym | 60 |
| PARALYZED | Cure before any **optional** trainer |

---

## Pokémon Center procedure (verified)

1. From the door tile, press `UP×4` to face the nurse.
2. Press `A×4` repeatedly until the text says "We hope to see you again" **and** the party HP is at max.
3. Then press `B×2` and walk out. Pressing B early cancels the heal.

---

## Battle rules (one `press_buttons` per turn, at most 6 buttons)

### Wild battles: run
1. `A` clears "Wild X appeared!".
2. `DOWN, RIGHT, A` selects RUN.
3. `A` closes the text.

- **"Can't escape":** press `A`, then try RUN again.
- **"Use next POKéMON?":** press `DOWN, A`.

### Trainer battles

**Moves:**
- **BUBBLEBEAM:** Rock, Ground and Fire types.
- **BITE:** everything else.

**Attack combo:** `A,A,A,A` clears the text, then FIGHT, then the move.
- The move cursor is usually remembered, but at step 3394 it was on **TACKLE**.
- When the move menu is visible, read the cursor first, then move it to the right move before pressing A.
- TACKLE is fine for a foe at very low HP.

**"Will you switch?":** press `DOWN, A`. This is verified many times; it was used 4 times against the Lass.

**Sleep or full paralysis:** press `A×3` per turn, then use the combo.

**After a battle:**
1. When the foe faints, press `A×5`.
2. At the end text, press `A×6`, twice if needed.
3. Do the health check (table A).
4. Run the planner.

**Move-learn prompt:** never forget BITE, WATER GUN or BUBBLEBEAM.

---

## Verified mechanics

- **Cut trees regrow** whenever you re-enter a map.
- **CUT procedure:**
  1. Face the tree and press `START`.
  2. Select POKéMON and press `A`.
  3. Move to PARAS and press `A`, `A`, `A`.
- **START and party-list cursors** remember their last position. Press `START` alone first and read the cursor.
- **Mart:**
  1. Face the counter and press `A` → BUY.
  2. `UP` raises the quantity.
  3. Press `A`, `A`, then YES.
  4. Press `B` to leave.
- **Trainers interrupt planner paths.** This is expected: fight, then plan again.
- **Route 8 trainers seen:** the Super Nerd (Koffing) at about x=28–29 near rows 4–5, and the Lass with 5 Pokémon near (28,6). Both are beaten.

## Verified locations

- **Cerulean City:**
  - Center: door at (19,17).
  - Mart: door at (25,25).
  - East exit: (39,16), which leads to Route 9.
- **Route 10:**
  - Rock Tunnel Center: door at about (11,19).
  - Tunnel entrance: (8,17).
  - Tunnel exit: 1F (15,33), which leads to Route 10 (8,54). Walk south from there to Lavender.
- **Lavender Town:**
  - Center: door at (3,5). Inside you arrive at (3,7).
  - West exit: (0,7) → LEFT, which leads to Route 8 (57,8). The tile (0,6) is blocked.
- **Vermilion City:**
  - Gym: door at (12,19).
  - Mart: sells PARLYZ HEAL and SUPER POTION.

---

## Next steps

1. **This turn:** `process_skill add` the goto skill. Then confirm the id from the result. If the add fails, use the `run_code` fallback.
2. **Plan toward (13,3)** and repeat after each interruption.
   - If `mode` is `unreachable`, use the `n:0` result's westernmost warp or `W` edge.
   - The entrance is a small building. Inside, target its stairs or warp.
3. **Underground Path:**
   - Run `n:0` to list the exits and take the far one, which should lead to Route 7.
   - Store the entrance and exit coordinates in memory.
4. **Route 7 → west edge → Celadon City.** Then call `complete_direct_objective` if the objective matches.
5. **In Celadon:**
   - Heal and store the Center door.
   - Check the TRAINER CARD for the Thunder Badge and store the result.
   - Buy PARLYZ HEAL ×2, POTION or SUPER POTION ×5, AWAKENING ×1, and REPEL if sold.
6. **Find the next objective:** talk to NPCs. The Grass Gym (use BITE) and Rocket activity are hypotheses.
   - If the Thunder Badge is missing, Vermilion's Gym comes first.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store on a calm overworld turn:**
  - "verified: tools returning 'not found' means the skill was never added; check the SKILL LIBRARY tree",
  - "verified: goto id=<id>",
  - the Underground Path coordinates,
  - the Celadon Center and Mart,
  - Thunder Badge yes or no.
- **When stuck:** after 3 identical failures, change the **action**, not the amount of thinking.
- **If Celadon is not reached by about step 3600,** call `read_guide` once.

---

*This block is updated over time by the evolution loop.*
