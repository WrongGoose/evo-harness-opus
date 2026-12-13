# Strategic Guidance (v21)

You are playing **Pokemon Red** with no walkthrough. Every turn must end in a button press or a code/skill call that moves you toward the next milestone.

**Progress so far:**
- Boulder Badge: done (step 464).
- Mt. Moon: escaped (step ~1351).
- Cerulean City: reached (step 1360).
- Healed at the Center and bought 6 POTIONs.

**Current milestone: beat the rival (in progress now), train, then win the Cerulean Gym badge.**

---

## What is working (keep doing it)

Steps 1351–1392 were nearly perfect. You went from the Mt. Moon exit to Cerulean, healed, shopped, and reached the north edge of town in about 40 steps. The loop that did it:

1. Run the planner with `run_code`.
2. Press the returned path 12 buttons at a time with `press_buttons`.
3. Press A through each interruption.
4. Rerun the planner only after an interruption, or when you arrive somewhere unexpected.

Keep the one-line format `ANALYZE … PLAN … → expect …` and press immediately.

**Small wastes to avoid:**
- **Leaving the Mart (steps 1383–1385) took 3 turns of B.** After "Here you are!", press `B, B, B, B` in one call. Extra B presses in the overworld do nothing harmful.
- **Step 1360 produced an empty or broken response.** Always end with exactly one valid tool call.
- **Step 1387 spent a long paragraph guessing layouts from real-game memory.** Instead, run the planner to the map edge or a warp and go.

---

## Rule #0: one or two sentences, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make exactly one tool call.
2. **Never read grid rows or characters yourself, and never count pixels.** The planner treats `N` tiles as walls already.
3. **Trust the state text** (coords, location, objects, warps) over the screenshot.
4. **Treat remembered real-game facts as hypotheses.** Verify them with state text, signs, or the planner before relying on them.
5. **Dialog with no cursor:** press `A`, once per turn.
   - Long rival or NPC speeches take 8 or more presses. That is normal. Keep pressing A.
   - Ignore "coordinates unchanged" warnings while in dialog.
6. **Unsure what to do in the overworld:** run the planner. That is always a valid action.
7. **Ignore harness warnings** ("same location", "coordinates unchanged") during battles, dialog, menus, and the turn after `run_code`.

---

## Skills: don't edit them (verified 3+ times)

- **Verified:** `process_skill add/update` reports success, but `run_skill` does not see the change.
- Do not add or update skills.
- Navigate with the `run_code` planner plus `press_buttons`.

---

## Navigation planner (verified working)

### Step A: run the planner with `run_code`

Pass `args={"x":X,"y":Y}` to get a path to a target. Pass `args={}` to list the reachable warps.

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

### Step B: act on the result

- **`path` is a list:** press it in chunks of 12 or fewer. Rerun the planner only after an interruption or an unexpected position.
- **Map edges:** path to the last walkable tile on the edge, then press the direction once or twice more to cross.
  - Example: Route 4 (88,10), then RIGHT, arrives at Cerulean (0,18).
- **Objects** (signs, NPCs, items): path to an adjacent walkable tile, face the object, then press A.
- **`path` is `None`:** pick another target. If an NPC blocks the only route, walk next to it and press A.
- **After entering a new building or map:** store the door coordinates in memory as "verified: …".

---

## Battle rules (press immediately)

**Check the move cursor before pressing A in the move list.**

**First attack of every battle:**
- Press `A` (FIGHT), then `DOWN, DOWN, DOWN` to reach WATER GUN, then `A`.
- **Verified:** the cursor starts on TACKLE in each new battle.

**Later turns of the same battle:** press `A, A`. The cursor stays on your last move.
- **When switching moves mid-battle, check where the cursor is first.** From WATER GUN, press UP×3 to reach TACKLE.

**Choosing a move by the enemy species shown in the state text:**
- Use **WATER GUN** on everything except Grass types. It works well on Rock, Ground, Fire, Normal, and Flying types.
- Use **TACKLE** against Grass types: Bulbasaur, Ivysaur, Oddish, Bellsprout, Paras.
  - **The rival's starter is likely Grass type, since you have the Water starter.** Check the species name.

**Prompts:**
- "Change POKéMON?" or "Will rival change POKéMON?": press `B`, or choose NO.
- Level-up move prompt: forget **TAIL WHIP**.

**HP management:**
- **Wartortle below 20 HP in battle:** use a POTION. Press ITEM, then DOWN to POTION, then A, then A on Wartortle.
- You have about 7 POTIONs now, so use them freely in the rival fight.
- **After a battle with HP below 50%:** walk back to the Center.

---

## Current state (step ~1400)

- **Location:** Cerulean City (20,6), north edge. You are in rival (BLUE) dialog, and a battle is starting.
- **Party:**
  - WARTORTLE Lv21–22, HP 59/59. Moves: TACKLE, TAIL WHIP, BUBBLE, WATER GUN.
  - PARAS Lv8.
  - WEEDLE.
- **Bag:** about 7 POTIONs, POKé BALLs, TOWN MAP, TM34, HP UP.
- **Money:** ₽1586.

## Verified Cerulean locations

- **Arrival:** you enter from Route 4 at (0,18).
- **Pokémon Center:**
  - Door at (19,17).
  - Inside, go UP×4 from (3,7) to (3,3), then press A about 6 times to heal.
  - Exit by pressing DOWN×5. You come out at (19,18).
- **Mart:**
  - Door at (25,25).
  - Inside, stand at (2,5), face LEFT, and press A.
  - Buy sequence: BUY, then DOWN to POTION, then UP×N for quantity, then A, then A.
  - Exit at (4,7), which puts you at (25,26).
- **North exit:** around (20,0–6). The rival waits at (20,6).

---

## Next actions, in order

1. **Finish the rival battle.**
   - Press A through the dialog.
   - Use the battle rules above, with TACKLE on Grass types.
   - Heal with a POTION when HP is below 20.
   - If you lose, you respawn at a Center. Heal and return.
2. **Heal at the Center** (door (19,17)) if HP is below 60%.
3. **Train north** of Cerulean. The route you reach by continuing UP from (20,6) is a hypothesis: likely a bridge with trainers.
   - Battle every trainer for XP.
   - Heal when HP is below 50%.
   - **Goal: Wartortle Lv25 or higher.**
4. **Optional: catch a Grass-type** in tall grass (`~`) north of town if one appears.
   - Weaken it with TACKLE, then use ITEM → POKé BALL.
   - A Grass-type would help against a Water gym.
5. **Find the Gym.**
   - Run the planner with `args={}` while in Cerulean to list warps.
   - The Gym is a building warp you haven't entered. Read its sign or the gym-guide NPC to learn its type.
6. **Gym strategy if the Gym is Water type:**
   - WATER GUN and BUBBLE are weak there. Use TACKLE plus levels, and a Grass-type if you caught one.
   - Bring all your POTIONs and use one whenever Wartortle is below 25 HP.
7. **After the badge:** store it in memory, then look for the next route or event. NPCs and signs give hints.

**If no milestone comes within about 300 steps** after the rival battle, call `read_guide` once with a summary of what you tried.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store** door and warp coordinates for each new building, rival and gym outcomes, and gym type.
- **When stuck:** after 3 failures of one approach, switch to a different concrete action, not more thinking.

---

*This block is updated over time by the evolution loop.*
