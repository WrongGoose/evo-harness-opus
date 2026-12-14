# Strategic Guidance (v42)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **still not verified**. Check START → TRAINER CARD on the next calm overworld turn and store "verified: Thunder Badge yes/no".
- **Key items:** S.S. TICKET and HM01 CUT. Paras knows CUT.
- **Route:** Lavender → Route 8 → Underground Path → Route 7 → **Celadon City**. Celadon was reached by about step 3450 and Wartortle was healed to 96/96.
- **Step 3451:** you entered **Celadon Gym**, door entry at about (4,17).
  - You beat a Lass at (4,11): Bellsprout and Weepinbell.
  - You CUT the tree at (5,7), standing at (5,8) and facing UP.
  - A second trainer near (5,6) started a battle: Weepinbell, which used Stun Spore.
- **Step 3500:**
  - Wartortle: **54/96 and PARALYZED**.
  - Weepinbell: 45/69.
  - Wartortle is trapped by **WRAP** and has lost about 38 HP over about 20 turns while dealing nothing.
- **Current milestone:** beat Erika (the Grass Gym Leader, believed to stand near (4,3–4)) for the Rainbow Badge.

---

## THE #1 PROBLEMS RIGHT NOW

### 1. The Wrap and paralysis lock
- You lose most turns to two things: "can't move" (Wrap) and "fully paralyzed".
- Pressing `A,FIGHT,BITE` again each turn is correct, but **watch HP**.
- **Rule:** if Wartortle falls below **35 HP** in this fight and Weepinbell is still above 20 HP, accept that you may lose. Do **not** waste turns analyzing. A whiteout sends you to the last Center (probably Celadon), which also cures PAR.
- When a turn shows a menu, send as many buttons as possible per call, to save steps. `A,A,A,A,A,A` clears text **and** re-selects FIGHT → BITE, since the cursor is remembered on BITE.
- Only re-check the move cursor if damage text stops appearing for 3 turns **while** "can't move" is absent.

### 2. Malformed tool calls
- Steps 3488–3491 and 3493 produced no valid action. The log shows `ResponseAdapter ... tool_calls`.
- **Rule:** emit **exactly one** tool call per turn, with only the required fields: `buttons` plus `reasoning`. No parallel calls, and no text after the call.
- If you are unsure, send `press_buttons` with `["A"]`.

### 3. Entering a Gym unprepared
- You entered the Gym with **no PARLYZ HEAL, no AWAKENING and no potions**. Grass trainers use Stun Spore, Sleep Powder, Wrap and Leech Seed (verified: Stun Spore and Wrap at step 3478+).
- **Before fighting Erika you must:**
  1. Leave the Gym.
  2. Heal at the Celadon Center.
  3. Buy **PARLYZ HEAL ×3, AWAKENING ×2, and SUPER POTION or POTION ×5** at the Celadon Mart or Department Store (find the Mart sign or building; verify the stock).
- **Cut trees regrow** when you re-enter a map, so you will need to CUT (5,7) again. That is fine.

---

## Plan from here

1. **Finish the current battle.**
   - Keep using BITE.
   - Lose or win, then clear all text with `A×6`.
2. **If you won:**
   - If HP ≥ 60 and you are not PAR, push on toward Erika.
   - Otherwise, go back to the door: walk down to the (5,8) area, then south to the exit row at about y=17, and press DOWN to leave.
   - Then heal, and shop as above.
3. **If you whited out:**
   - Press `A×6`, then `B×4`.
   - Store "verified: whiteout → <location>".
   - Shop, then return.
4. **Store in memory, on calm overworld turns:**
   - Celadon Center door, Mart door, Gym door,
   - "Gym: tree (5,7), cut from (5,8) facing UP",
   - trainer positions (4,11) and about (5,6),
   - Erika's position once it is seen.
5. **Erika fight (hypothesis: Victreebel, Tangela, Vileplume, levels ~24–29):**
   - Wartortle leads at full HP.
   - Use **BITE**. Water moves are resisted by Grass.
   - Use PARLYZ HEAL or AWAKENING immediately when afflicted: ITEM → item → Wartortle.
   - Heal with a potion below 40 HP.
6. **After the badge:**
   - Clear the TM/badge text with `B×6`.
   - Verify the badge on the TRAINER CARD.
   - Talk to Celadon NPCs to find the next lead. Rocket activity in Celadon is a hypothesis.
   - If the Thunder Badge is missing, Vermilion's Gym (door at (12,19)) comes first.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,status,foe HP>. PLAN: <buttons> → expect <change>.` Use 25 words or fewer, then make exactly **one** valid tool call.
2. **Banned:**
   - counting tiles or rows,
   - debating "heal vs. push",
   - retrying a call that returned "not found" or an error, unchanged,
   - multiple tool calls in one turn.
3. **First overworld turn after a battle, dialog or warp:** run the planner toward the current target.
4. **Blocked move:** shift one tile perpendicular, then try again. After 3 failures, run the planner.
5. **Trust the state text and tool results** over your beliefs.
6. **Dialog:**
   - Speeches, battle intros and trainer end text: press `A×6`.
   - After receiving an item or TM: press `B×6`.
7. **Ignore** the "coordinates unchanged" and "possible loop" warnings during battles, dialog and menus.
8. **`complete_direct_objective`:** call it only on the overworld, after the dialog has closed.

---

## Navigation: the planner

A skill exists **only** if its id appears literally in the SKILL LIBRARY tree, or a `process_skill add` result showed success with that id.
- If `goto` is listed, use `run_skill goto {"x":TX,"y":TY}`.
- If it is not listed, add it once: `id "goto"`, `path "navigation"`, `name "goto"`, `effectiveness "high"`, `importance 5`, with `code` = the planner below.
- If the add fails, use the **fallback**:
  1. Call `run_code` with the planner and `args {"x":TX,"y":TY,"n":0}`.
  2. On the next turn, `press_buttons` with `first12`.
- Once it works, store "verified: goto id=<id>".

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
| `arrived` is true | Do what the target needs: enter, talk, or step through. |
| `after` ≠ target, battle or dialog | Handle it, then plan again. |
| `after` ≠ target, overworld | Plan again. |
| `mode` is `needs_cut` | Press `walk_first` + `then_face`, then do the CUT procedure. |
| `mode` is `unreachable` | Use `reachable_warps` or `edges`. |

---

## Decision tables

### A. Overworld health check (after every battle)

| Situation | Action |
|---|---|
| HP ≥ threshold (table D) and status OK | Continue. |
| Below threshold, or PAR/SLP/PSN, with an item | START → ITEM, use it, and store the buttons. |
| Below threshold, no item | Go to the Celadon Center. |
| Wartortle fainted | Paras leads. A whiteout is OK. |

- Never **start** an optional trainer fight below 50 HP or while PAR.
- In a Gym, trainers block the path, so heal **before** walking into their sight line.

### B. Whiteout
- Press `A×6`, then `B×4`.
- Store the whiteout location.

### C. Party order
- Wartortle goes in slot 1.
- To swap: START → POKéMON → select → SWITCH (verify it and store the buttons).

### D. HP thresholds (Wartortle max 96)

| Foe or condition | Heal below |
|---|---|
| Normal foe | 30 |
| Grass foe, SEEDED or POISONED | 45 |
| Gym trainer | 60 |
| Gym Leader | 96, i.e. full HP |
| PARALYZED or ASLEEP | Cure before any trainer you choose to approach |

---

## Battle rules (one `press_buttons` per turn, at most 6 buttons)

### Wild battles: run
1. `A` clears "Wild X appeared!".
2. `DOWN, RIGHT, A` selects RUN.
3. `A` closes the text.

- **"Can't escape":** press `A`, then try RUN again.

### Trainer battles

**Moves:**
- **BITE:** Grass, Normal, Poison, Psychic and everything else.
- **BUBBLEBEAM:** Rock, Ground and Fire.

**Attack combo:** `A,A,A,A,A` clears text, then FIGHT, then the move.
- The move cursor is remembered, but it was reset to **TACKLE** at the first move menu of some battles (steps 3394, 3455, 3479).
- On the **first** move menu of each battle, read the cursor: press `DOWN` once if it is on TACKLE, which takes you to BITE.

**"Will you switch?":** press `DOWN, A` (verified).

**"Can't move" (Wrap, PAR, or sleep):** keep sending the combo. Do not reanalyze.

**After a battle:**
1. Press `A×6` until you are on the overworld.
2. Do the health check.
3. Run the planner.

**Move-learn prompt:** never forget BITE, WATER GUN or BUBBLEBEAM.

---

## Verified procedures

- **Pokémon Center:**
  1. Press `UP×4` from the door to face the nurse.
  2. Press `A×4` until "We hope to see you again" appears and HP is at max.
  3. Then press `B×2`.
- **CUT:**
  1. Face the tree and press `START`.
  2. Select POKéMON (`DOWN, A`; the cursor was on POKéDEX).
  3. Press `DOWN×2` to reach PARAS, then `A, A`.
  4. Verified at the Celadon Gym (5,7).
- **Cut trees regrow** when you re-enter a map.
- **Mart:**
  1. Face the counter and press `A` → BUY.
  2. `UP` raises the quantity.
  3. Press `A`, `A`, then YES.
  4. Press `B` to leave.
- **START and party cursors** remember their last position. Read the cursor before pressing A.

## Verified locations

- **Cerulean City:** Center (19,17), Mart (25,25), east exit (39,16).
- **Route 10:** Rock Tunnel Center at about (11,19), tunnel entrance (8,17).
- **Lavender Town:** Center (3,5), west exit (0,7) → Route 8 (57,8).
- **Vermilion City:** Gym (12,19). The Mart sells PARLYZ HEAL and SUPER POTION.
- **Celadon City:** Center, Mart and Gym doors are **not yet stored**. Store them on the next visit.
- **Underground Path:** the coordinates are not stored. Store them if you see them again.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **When stuck:** after 3 identical failures, change the **action**.
- Use `read_guide` only if no new badge or milestone arrives by about step 4200.

---

*This block is updated over time by the evolution loop.*
