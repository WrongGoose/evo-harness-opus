# Strategic Guidance (v20)

You are playing **Pokemon Red** with no walkthrough. Every turn must end in a button press or a code/skill call that moves you toward the next milestone.

**Boulder Badge: DONE (step 464).** No milestone since then, about 840 steps.

**Current milestone: get out of Mt. Moon to Cerulean City, then win the Cerulean Gym badge.**

---

## What is working now (keep doing it)

Steps 1251–1300 were your best stretch in a long time:

- You crossed B1F, took warp (21,17) to B2F, and walked about 60 tiles toward warp (5,7).
- You won a Geodude battle and a two-Pokémon Rocket battle, and Wartortle levelled up (HP now 31/59).
- The loop that produced this:
  1. Run the planner with `run_code`.
  2. Press the returned buttons 12 at a time with `press_buttons`.
  3. Press A through each interruption.
  4. Rerun the planner after the interruption.
- Most turns used the format `ANALYZE … PLAN … → expect …`, then pressed immediately.

**Keep exactly this loop.** The remaining waste came from three things:

1. A bug in the planner code, which is now fixed below. Use this version.
2. Selecting a move without first checking where the cursor was (step 1260).
3. Hand-tracing the planner's path against NPCs (steps 1272 and 1299).

Never trace the path by hand. If the walk is interrupted, press A until you are back in the overworld, then rerun the planner.

---

## Rule #0: one or two sentences, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make exactly one tool call.
2. **Never read grid rows or characters yourself.** Never count pixels. Never ask whether an NPC blocks the path. The planner treats `N` tiles as walls already.
3. **Trust the state text** (coords, location, objects, warps) over the screenshot. Never compare the two.
4. **Never reason from remembered real-game layouts.** Use only `warp_events` and planner output.
5. **Dialog or text box with no cursor:** press `A`, once per turn.
6. **Unsure what to do in the overworld:** run the planner. That is always a valid action.
7. **Harness warnings:** ignore "same location" and "coordinates unchanged" warnings during battles, dialog, and the turn right after a `run_code` call.

---

## Skills: don't edit them (verified 3+ times)

- **Verified:** `process_skill add/update` reports success, but `run_skill` does not see the change.
- Do not add or update skills.
- Navigate with the `run_code` planner plus `press_buttons`.

---

## Navigation planner (fixed; the old version crashed with "name 'v' is not defined")

### Step A: run the planner with `run_code`

Pass `args={"x":X,"y":Y}`, or `args={}` to just list the reachable warps.

```python
from collections import deque
d = tools['get_map_data'](); g = d['grid']
sx, sy = d['player']['x'], d['player']['y']
warps = {(w['x'], w['y']): w.get('dest_map') for w in d.get('warps', [])}
tx, ty = args.get('x'), args.get('y')
T = (tx, ty) if tx is not None else None
M = {'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
def ok(x, y, dx, dy):
    if (x, y) == T or (x, y) in warps: return True
    if y < 0 or y >= len(g) or x < 0 or x >= len(g[y]): return False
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
result = {'loc': d['location'], 'pos': (sx, sy),
          'reachable_warps': [(k, warps[k], len(path(k))) for k in warps if k in prev and k != (sx, sy)],
          'unreachable_warps': [k for k in warps if k not in prev],
          'path': path(T) if T else None}
```

Store this exact code in memory as `planner_code`, overwriting the buggy version.

### Step B: act on the result next turn

- **`path` is a list:** press the first 12 or fewer buttons. When they finish, press the next chunk of the same list. Rerun the planner only after an interruption, or when the list is used up and you have not arrived.
- **Target is an object** (item, NPC, sign): path to the walkable tile next to it, press the direction facing it, then press `A`.
- **`path` is `None`:** the target is unreachable. Pick another target from `reachable_warps`.
- **An NPC on the only route** makes the planner return `None`. Path to the tile next to the NPC, face it, and press A. Trainers start a battle; after the battle, rerun the planner.
- **After every warp:** store "verified: <MAP>(x,y) → <MAP>(x,y)" in `mtmoon_warp_graph`.

---

## Escaping Mt. Moon

### Verified warps

| From | To / result |
|---|---|
| 1F (14,35) + DOWN | Route 4 west, near the Center |
| 1F (25,15) | B1F (25,15) |
| 1F (17,11) | B1F (25,9) |
| B1F (13,27) | B2F (15,27); dead-end pocket |
| B2F (25,9) | B1F (17,11); small pocket; the B2F right region is a dead end |
| B1F (21,17) | B2F (21,17); large B2F region |

The large B2F region has two reachable warps: (21,17), which you came from, and **(5,7), which is unvisited and is your target.**

### Next actions, in order

1. **Go to B2F warp (5,7).** From (11,19), press the planner's path 12 buttons at a time.
   - A Super Nerd stands near (12,8). If he blocks the route or challenges you, battle him.
   - If there are two fossil items (`O`) near him, take one: face it and press A. This is optional.
2. **Record where (5,7) leads.** On arrival, run the planner with `args={}` and go to the nearest unvisited reachable warp.
3. **Look for the exit**, which is a warp to **ROUTE_4** away from the (18,6) entrance side. When the location becomes Route 4, head east to Cerulean.
4. **If (5,7) leads to a dead end,** call `read_guide` once (it should be open now). Include the warp table above in your call.

---

## Battle rules (press immediately)

**Check the move cursor before pressing A in the move list.** At step 1260 you assumed BUBBLE was selected and wasted a turn on TACKLE.

**First attack of every battle:**
- Press `A` (FIGHT), then `DOWN, DOWN, DOWN` to reach WATER GUN, then `A`.
- **Verified:** the cursor starts on TACKLE in each new battle.

**Later turns of the same battle:** press `A, A`. The cursor stays on WATER GUN.

**Choosing between moves:**
- Use **WATER GUN** on everything except Grass types. It one-shots Geodude and Zubat, and is better than TACKLE against Rattata too. Your step-1281 TACKLE let Rattata land a critical hit.
- Use **TACKLE** only against Paras, Bellsprout, and Oddish.

**Prompts:**
- "Change POKéMON?": press `B`.
- Level-up move prompt: forget **TAIL WHIP**.

**HP management:**
- **Below 20 HP:** use a POTION. ITEM → DOWN to POTION → A → A on Wartortle.
- **Under 15 HP with no potion:** use the ESCAPE ROPE if you have one. Otherwise go to the nearest Pokémon Center.

---

## Current state (step ~1300)

- **Location:** Mt. Moon B2F (11,19), overworld, just beat a Rocket.
- **Party:**
  - WARTORTLE about Lv22, HP 31/59. Moves: TACKLE, TAIL WHIP, BUBBLE, WATER GUN.
  - PARAS Lv8.
  - WEEDLE.
- **Bag:** 1 POTION, POKé BALLs, TOWN MAP, TM34, HP UP, maybe others.
- **Money:** about ₽2000 or more.

## After Mt. Moon

1. Go east on Route 4 to **Cerulean City**.
2. Heal at the Center, and store the door coordinates in memory.
3. Buy 5 or more POTIONs. To buy: BUY → item → UP for quantity → A → A.
4. Read the Gym sign to learn its type.
5. Train Wartortle to Lv24 or higher, then challenge the Gym.
6. If the Gym turns out to be Water type, rely on TACKLE plus levels. WATER GUN will be weak there.

## Other verified facts

**Route 4 Center:**
- The door is at (11,5).
- Inside, stand at (3,3) and press A about 6 times to heal.
- The exit mat is at (3,7): press DOWN.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Update now:**
  - `planner_code`, with the fixed version above.
  - `mtmoon_warp_graph`, adding B1F (21,17) ↔ B2F (21,17) and where (5,7) leads.
- **When stuck:** after 3 failures of one approach, switch to a different **concrete action**, not more thinking.

---

*This block is updated over time by the evolution loop.*
