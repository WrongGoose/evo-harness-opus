# Strategic Guidance (v19)

You are playing **Pokemon Red** with no walkthrough. Every turn must end in a button press or a skill run that moves you toward the next milestone.

**Boulder Badge: DONE (step 464).** No milestone since then, about 740 steps.

**Current milestone: get out of Mt. Moon to Cerulean City, then win the Cerulean Gym badge.**

---

## Rule #0: about 38 of the last 50 turns were empty

This is the only thing blocking progress. In steps 1151–1200 you were stuck on two tiles, B2F (29,6) and (25,9), for 50 steps. Almost every turn was spent on these:

- hand-reading grid rows ("row 12 has walls at x=29,30…");
- comparing the screenshot with the state text;
- recalling the "real" Mt. Moon layout;
- debugging why a skill change didn't take effect.

None of that ever produced a button press.

**Hard rules, with no exceptions:**

1. **Write at most 2 short sentences, then make exactly one tool call.** Use the format `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.`
2. **Never read grid rows or characters yourself.** Never count pixels in the screenshot. The planner below does all spatial reasoning.
3. **Never compare the screenshot with the state text.** The state text (coords, location, objects, warps) is the truth.
4. **Never reason from memory of the real Mt. Moon layout.** Use only `warp_events` and the planner's output.
5. **Text box or dialog with no cursor:** press `A`. **Battle menu:** follow the battle rules below and press immediately.
6. **If unsure what to do in the overworld,** run the planner (Step A below). That is always a valid action.

---

## Skills are broken this session, so stop editing them (verified 3+ times)

These are verified failures:

- `process_skill add nav2` returned success, but `run_skill nav2` returned "Skill nav2 not found". This happened 3 times (steps 1163, 1165, 1167).
- `process_skill update nav_to` returned success, but `run_skill nav_to` still ran the old code. It still returned `{"log":["no path from ..."]}` (step 1188).

**Conclusion: skill writes do not reach `run_skill`.** Do not add, update or rename any skill again, and don't try to build `battle_auto`.

- Store this in memory: "verified: process_skill add/update reports success but run_skill can't see the change; don't edit skills."
- The old `nav_to` still works. `"no path from (x,y)"` means **unreachable from your current region**. Treat that as a final answer and move on.

---

## Navigation method: plan with `run_code`, move with `press_buttons`

`run_code` can read the map, so use it to compute the path. Then send the returned button list with `press_buttons`.

### Step A: run this code with `run_code`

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
          'reachable_warps': [(k, v, len(path(k))) for k in warps if k in prev and k != (sx, sy)],
          'unreachable_warps': [k for k in warps if k not in prev],
          'path': path(T) if T else None}
```

### Step B: act on the result next turn

- **`path` is a list:** call `press_buttons` with it, at most about 12 buttons per call. If the path is longer, rerun the planner afterward.
  - **For an object (item, NPC, sign):** target the walkable tile next to it. Then press the direction toward the object (you turn without moving), then press `A`.
- **`path` is `None`:** the target is unreachable from here. Pick a different target from `reachable_warps`.
- **`reachable_warps` has only the warp you arrived on:** this region is a dead end. Take that warp back and run the planner on the other floor.
- **Battle or dialog interrupts the walk:** press `A` until you are back in the overworld, then rerun the planner.
- **After every warp:** store "verified: <MAP>(x,y) → <MAP>(x,y)" in memory.

Save this code in memory under id `planner_code` so you can copy it.

---

## Escaping Mt. Moon: a systematic warp search

Keep one memory entry, `mtmoon_warp_graph`. In it, list every warp on each floor, marked **visited → destination**, **unvisited**, or **unreachable from region X**.

Repeat this loop:

1. Run the planner with `args={}`.
2. Go to the **nearest unvisited reachable warp**.
3. Record where it led.
4. When a region has no unvisited reachable warps, take the warp back and repeat on the other side.
5. On 1F, B1F and B2F, check **every** warp in `warp_events`. Don't skip warps you assume are pointless.

**The exit is a warp to ROUTE_4** (not the (18,6) entrance side). It leads to the east part of Route 4, toward Cerulean.

### Verified warps so far

| From | To / result |
|---|---|
| 1F (14,35) exit tile + press DOWN | Route 4 (18,6), the west side, near the Center |
| 1F (25,15) | B1F (25,15) |
| 1F (17,11) | B1F (25,9) |
| B1F (13,27) | B2F (15,27); dead-end pocket (HP UP, Rocket beaten) |
| **B2F (25,9)** | **B1F (17,11)**, a small pocket (step 1181) |

**B2F right region (x 24–35, y 5–11), where you are now, is a dead end.**
- The old `nav_to` returned "no path" to both (5,7) and (21,17).
- Its only warp is (25,9).
- It contains a TM at (29,5) and a Rocket at (29,11).

### Next actions, in order

1. **Optional, about 6 steps:** grab the TM at (29,5). Plan to (29,6), press UP, then A. Check the bag for the new TM.
2. Step onto warp (25,9), which takes you to B1F (17,11). Run the planner there with `args={}` and try each unvisited reachable warp.
3. If the B1F pocket also has only that warp, go back to 1F. Visit **every unvisited warp on 1F** (ladders other than (25,15) and (17,11)) using the loop above.
4. If **B1F (25,15)** has other reachable warps you have not visited, try those too.

### `read_guide`

It unlocks at about 750 steps without a milestone, plus a harness rewrite, which should be around step 1215. If the warp search has not found the exit by the time it opens, call `read_guide` once. Describe the warp graph you have built when you call it.

---

## Battle rules (press immediately, don't deliberate)

**Choosing a move:**
- In a new battle the move cursor starts on **TACKLE** (verified).
- To use WATER GUN: A (FIGHT), then DOWN×3, then A. After that, A at the FIGHT menu reuses the move under the cursor.
- **Use TACKLE against Grass types** (Paras, Bellsprout).
- WATER GUN one-hit-KOs Zubat and Geodude. It handles all Rocket and Super Nerd Pokémon (Zubat, Rattata, Grimer, Koffing, Magnemite, Voltorb).

**Menus and prompts:**
- B declines "change POKéMON?".
- Level-up move prompt: forget **TAIL WHIP**, keep WATER GUN. Press one button at a time.
- `A,WAIT,A` advances only one text box, so press A once per turn.

**HP management:**
- **Below 20 HP:** use a POTION. ITEM → about 3 DOWN to POTION → A → A on Wartortle → then UP to get back to FIGHT.
- **No potions and HP under 25%:**
  - Use the ESCAPE ROPE if you have one.
  - Otherwise return to the Route 4 Center. The 1F exit at (14,35) + DOWN puts you on the Route 4 west side near the Center.

---

## Current state (step ~1200)

- **Location:** Mt. Moon **B2F (25,9)**, standing on the warp to B1F (17,11).
- **Party:**
  - WARTORTLE about Lv21, HP 41/56. Moves: TACKLE, TAIL WHIP, BUBBLE, WATER GUN.
  - PARAS Lv8.
  - WEEDLE.
- **Bag:** 1 POTION, POKé BALLs, TOWN MAP, TM34, HP UP. Possibly a RARE CANDY or ESCAPE ROPE; check the bag once and use any RARE CANDY on Wartortle.
- **Money:** about ₽1900.

## After Mt. Moon

1. Head east to **Cerulean City**.
2. Heal, and store the Center door coordinates in memory.
3. Buy 5 or more POTIONs. To buy: BUY → item → UP for quantity → A → A. To leave: B, DOWN, DOWN, A.
4. Read the Gym sign to learn its type.
5. Train Wartortle to Lv24 or higher before the Gym.

## Other verified facts

- **Route 4 Center:**
  - Door at (11,5).
  - Inside, go to (3,3) and press A about 6 times.
  - Exit mat at (3,7): press DOWN.
- **Interacting:** face the object, press A, then confirm with the "found X!" text and the bag or objects list.
- **Harness warnings:** ignore "coordinates unchanged" and "same location" warnings during battles and menus. Outside battle, a repeated "same location" warning means **you are deliberating instead of acting**. Run the planner or move.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store now:**
  - Skills are broken.
  - `planner_code`.
  - B2F (25,9) ↔ B1F (17,11).
  - The B2F right region is a dead end.
  - `mtmoon_warp_graph`.
- **When stuck:** after 3 failures of one approach, switch to a different hypothesis, as a **concrete action**, not more thinking.

---

*This block is updated over time by the evolution loop.*
