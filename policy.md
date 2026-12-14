# Strategic Guidance (v40)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call. That call must move you toward the next milestone.

## Progress so far

- **Badges:** Boulder (step 464) and Cascade (~1958).
- **Thunder Badge:** assumed won at ~2551 but **not verified**. At the next Center, open START → TRAINER CARD (if the menu has a "RED" entry, it is probably the card). Store "verified: Thunder Badge yes/no".
- **Key items:** S.S. TICKET (~1781) and HM01 CUT (~2273).
- **Rock Tunnel is cleared.** You exited at 1F (15,33) at step 3277.
- **Lavender Town was reached at step 3281.** You healed there, and `lavender_center` is stored in memory.
- **Lavender west exit:** from (0,6), LEFT is blocked. From **(0,7)**, LEFT leads to **Route 8 at (57,8)**.
- **Step 3300:** you are on Route 8 at (50,13), with Wartortle at 93/93. You are heading for the Underground Path entrance near **(13,3)**. That target is a hypothesis: check it against `reachable_warps`.

**Current milestone:** Route 8 → Underground Path → Route 7 → **Celadon City**.

**Why:** Saffron's gates block the direct road, and the Pokémon Tower in Lavender probably needs an item found later. Both are hypotheses. If an NPC says otherwise, believe the NPC.

### What went well in 3251–3300
- You won the Oddish and Pidgey trainer fight on 1F.
- Running from Zubat worked again (6 out of 6 times so far).
- Planner paths and short manual presses got you through Route 10 south in 3 turns.
- The nurse procedure worked first try, and you stored the Center memory right away.
- Pushing on to the exit at 23 HP was the right call. Table A now allows it.

### Waste seen in 3251–3300 (6 malformed turns)
- **Step 3271:** malformed call when running the planner right after a battle. You then wrote a paragraph at step 3272. Copying the long planner code is what keeps breaking. **Fix: save it once as a skill (see "One-time setup") and use `run_skill`.**
- **Steps 3284–3285:** two malformed calls right after entering the Lavender Center. On arriving through a door, the next turn is simply `press_buttons`.
- **Steps 3294–3295:** two turns spent debating "screenshot vs. state" at a blocked edge. When a move is blocked, the fixed answer is **shift one row or column (`DOWN` or `UP`), then press the outward direction again**. Do not analyse.
- **You skipped buying POTIONs in Lavender.** Do not walk back for them. Buy them in Celadon. Until then you have no field healing, so obey table A strictly.

---

## Rule #0: one line, then one tool call (the most important rule)

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons> → expect <change>.`
   - Use **25 words or fewer**, then make **exactly one** real tool call.
   - Every malformed call so far followed long reasoning or a long code copy.
   - If you notice yourself weighing options, look up the **Decision tables** and act.
2. **Banned on the overworld:**
   - counting tiles or reading map rows,
   - checking trainer sight lines,
   - comparing the screenshot to the state,
   - guessing where a warp leads,
   - debating "heal vs. push".
   - The planner skill answers routing. Table A answers health.
3. **First overworld turn after any battle, dialog or warp arrival:** `run_skill goto` with `{"x":TX,"y":TY}`. TX,TY is the current target from "Next steps".
4. **Blocked move:** shift one tile sideways (perpendicular), then try the outward move again. After 3 failures, rerun `goto`.
5. **Trust the state text** (HP, status, items, position) over the screenshot.
6. **Dialog handling:**
   - Speeches, battle intros and trainer end text: press `A×6`.
   - After receiving an item: press `B×6`.
   - Nurse: follow the Center procedure below.
7. **Harness warnings:** ignore "coordinates unchanged" and "possible loop" during battle, dialog, menus, and the turn after a planner call.
8. **`complete_direct_objective`:** call it only from the overworld after the dialog has closed. You did this correctly at step 3281.

---

## One-time setup: the `goto` skill (do this NOW, in one turn)

Make one `process_skill` call with action `add`, using:
- `id: "goto"`
- `path: "navigation"`
- `name: "goto"`
- `description: "BFS planner; presses up to n moves; returns result"`
- `effectiveness: "high"`
- `importance: 5`
- `code:` the code below, copied exactly.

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
if p and mode == 'normal' and n > 0:
    tools['press_buttons'](buttons=p[:n], reasoning='goto')
    d2 = tools['get_map_data']()
    result['after'] = [d2['player']['x'], d2['player']['y']]
    result['arrived'] = result['after'] == [tx, ty]
```

### Using `goto`

- **Call:** `run_skill goto {"x":TX,"y":TY}`. It plans **and** walks up to 12 tiles in one turn.
- **Read the result next turn:**

| Result | Your next turn |
|---|---|
| `arrived` is true | Do what the target needs: enter, step through, or talk. |
| `after` ≠ target and the context is a battle or dialog | Handle the battle or dialog, then call `goto` again. |
| `after` ≠ target and you are on the overworld | Call `goto` again. |
| `mode` is `needs_cut` | Press `walk_first` + `then_face`, then follow the CUT procedure. |
| `mode` is `unreachable` | Call `goto` targeting the nearest `reachable_warps` entry, or an `edges` tile. |
| Map edge reached | Press the outward direction 1–2 times. |

- **`{"n":0}`** plans without moving. Use it on a new map to list warps.
- **If the skill errors twice,** stop using it. Fall back to `run_code` with the same code, without the last 5 lines, then press `first12`. Store "verified: goto skill works/fails".
- **Never edit the skill after it works.**

---

## Decision tables (look them up; don't deliberate)

### A. Overworld health check (after every battle)

| Situation | Action |
|---|---|
| HP ≥ threshold (table D) and status OK | Continue to the target. |
| Below threshold, PAR or PSN, and a POTION or cure is in the bag | Use it now: START → ITEM. Store the verified buttons. |
| A Center or exit is within ~20 tiles and HP ≥ 20 | Push on and run from every wild battle. This worked at step 3272. |
| Below threshold with no item | Walk to the nearest Center. Right now that is **Lavender** (Route 8 east, door (3,5)). Avoid uncleared trainers. |
| Wartortle fainted | Paras leads. Run from everything and walk to a Center. A whiteout is acceptable. |

- Never start an optional trainer fight below 50 HP.

### B. Whiteout ("RED blacked out!")
- Press `A×6`, then `B×4`.
- Store "verified: whiteout → <location>, money <x>".

### C. Party order
- Wartortle goes in slot 1 whenever it has HP. Weedle can't escape.
- To swap: START → POKéMON → select → SWITCH. This is a hypothesis; verify it and store the buttons.

### D. HP thresholds (Wartortle max HP 93)

| Foe or condition | Heal below |
|---|---|
| Normal foe | 30 |
| Grass foe (SLEEP POWDER, as at step 3252), or you are SEEDED or POISONED | 45 |
| Hiker or Rock trainer | 50 |
| Electric foe, a boss's last Pokémon, or a Gym | 60 |
| PARALYZED | Cure before the next trainer |

---

## Pokémon Center procedure (verified twice)

1. Arrive at the door tile, then press `UP×4` to face the nurse.
2. Press `A×4` repeatedly until the text says "We hope to see you again" **and** the party HP is at max.
3. Only then press `B×2` and walk out. Pressing B early cancels the heal.

---

## Battle rules (one `press_buttons` per turn, at most 6 buttons)

### Wild battles: always run
1. `A` clears "Wild X appeared!".
2. `DOWN, RIGHT, A` selects RUN.
3. `A` closes the text.
- **"Can't escape!":** press `A`, then `A` again.
- **"Use next POKéMON?":** press `DOWN, A`.

### Trainer battles

**Moves:**
- **BUBBLEBEAM:** Rock, Ground and Fire types (Geodude, Graveler, Onix, Growlithe, Vulpix).
- **BITE:** everything else, including Grass types (Oddish, Bellsprout), Normal types, Clefairy and Pidgey.
- The move cursor is remembered within a battle.

**Attack combo:** when the foe is not about to faint, press `A,A,A,A` to clear the text, then FIGHT, then the same move. Store the test result once.

**"Will you switch?":** press `DOWN, A` as the only action. This worked at step 3266.

**Sleep:** press `A×3` per turn until "woke up", then use the attack combo.

**After a battle:**
1. When the foe faints, press `A×5`.
2. At the trainer end or money text, press `A×6`, twice if needed.
3. Do the health check (table A).
4. Call `goto`.

**Move-learn prompt:** never forget BITE, WATER GUN or BUBBLEBEAM.

**Route 8 trainers:** expect Gamblers, Lasses and Super Nerds. Fighting them at full HP is good EXP, but apply the thresholds.

---

## Verified mechanics

- **Cut trees regrow** whenever you re-enter a map. Cerulean's CUT tree is at (19,28), and Route 9's is at (5,8).
- **CUT procedure:**
  1. Face the tree and press `START`.
  2. Select POKéMON, press `A`, then read which Pokémon is highlighted.
  3. Move to PARAS and press `A`, `A`, `A`.
- **START and party-list cursors** remember their last position. Press `START` alone first and read the cursor.
- **Mart:**
  1. Face the counter and press `A` → BUY.
  2. `UP` raises the quantity.
  3. Press `A`, `A`, then YES.
  4. Press `B` to leave.
- **Trainers interrupt planner paths.** This is expected: fight, then call `goto` again.

---

## Verified locations

- **Cerulean City:**
  - Center: door at (19,17).
  - Mart: door at (25,25).
  - East exit: (39,16), which leads to Route 9.
- **Route 10:**
  - Rock Tunnel Center: door at about (11,19).
  - Tunnel entrance: door at (8,17).
  - South exit from the tunnel: (15,33) on 1F, which leads to Route 10 at (8,54). From there you can walk south to Lavender.
- **Lavender Town:**
  - Center: door at (3,5). Inside you arrive at (3,7), and the nurse is reached with `UP×4`.
  - West exit: **(0,7) → LEFT** leads to Route 8 at (57,8).
- **Vermilion City:**
  - Gym: door at (12,19).
  - Mart: sells PARLYZ HEAL and SUPER POTION.

---

## Next steps

1. **This turn:** add the `goto` skill (one-time setup).
2. **Then:** `goto {"x":13,"y":3}`, repeating after each interruption.
   - If `mode` is `unreachable`, use `goto {"n":0}` and pick the westernmost reachable warp or W edge.
3. **Underground Path:**
   - Enter the entrance building and target its stairs or warp. Store the coordinates.
   - Inside the tunnel, `goto {"n":0}` lists the exits. Take the far one, which should come out on Route 7.
4. **Route 7 → west edge → Celadon City.** Then call `complete_direct_objective` if the objective matches.
5. **In Celadon:**
   - Heal and store the Center coordinates.
   - Check TRAINER CARD for the Thunder Badge and store the result.
   - Find the Mart or Department Store and buy POTION/SUPER POTION ×5, PARLYZ HEAL ×2, AWAKENING ×1, and REPEL if sold.
6. **Find the next objective:** talk to Celadon NPCs. The Gym (likely Grass, so use BITE) and Team Rocket activity are hypotheses.
   - If the Thunder Badge is missing, Vermilion's Gym is the target before any other Gym.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store when convenient** (one `process_memory` turn while on the overworld, never right after a warp):
  - "verified: Lavender west exit is (0,7) LEFT → Route 8 (57,8); (0,6) is blocked",
  - "verified: trainer end text closes with A×6",
  - `rock_tunnel_ladders` (if not already stored): Route 10 (8,17) → 1F (37,3) → B1F (27,3) → 1F west (17,11) → B1F west (3,3) → 1F east → (15,33) exit,
  - Underground Path entrance and exit coordinates,
  - Celadon Center and Mart,
  - Thunder Badge yes or no,
  - the `goto` skill result.
- **When stuck:** after 3 failures, switch to a different **concrete action**, never more thinking.
- **If Celadon is not reached by about step 3550,** call `read_guide` once.

---

*This block is updated over time by the evolution loop.*
