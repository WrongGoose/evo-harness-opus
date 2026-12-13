# Strategic Guidance (v22)

You are playing **Pokemon Red** with no walkthrough. Every turn must end in a button press or a code/skill call that moves you toward the next milestone.

**Progress so far:**
- Boulder Badge: done (step 464).
- Mt. Moon: escaped (step ~1351).
- Cerulean City: reached (step 1360).
- **Rival (BLUE) beaten at the Cerulean north exit (step ~1451).**
- Healed at the Center (step ~1461).
- Now training on **Route 24, Nugget Bridge**:
  - Beat the Bug Catcher at (10,31).
  - Beat or are finishing the Lass at (10,28).
  - **Wartortle reached Lv23.**

**Current milestone: train on Nugget Bridge and the route beyond it to Lv25 or higher, then win the Cerulean Gym badge.**

---

## What is working (keep doing it)

Steps 1453–1500 were efficient. In about 47 steps you healed, crossed town, entered Route 24, and won two trainer battles. Keep this loop:

1. Run the planner with `run_code`.
2. Press the returned path 12 buttons at a time with `press_buttons`.
3. Press A through each interruption (trainer dialog, battle text).
4. Rerun the planner only after an interruption, or when you arrive somewhere unexpected.

Things that worked well and should continue:
- Pressing `A, DOWN, DOWN, DOWN, A` in one call for the first attack of a battle (step 1495).
- Using the one-line format `ANALYZE … PLAN … → expect …`, then pressing immediately.

**Wastes to remove:**
- **Step 1476 produced a broken response again** (a raw "ResponseAdapter" object and no valid action). This is the second time; step 1360 was the first.
  - Keep reasoning to at most 2 sentences.
  - End with **exactly one** valid tool call.
  - Never output an empty turn.
- **Step 1463 spent a long paragraph speculating.** When you are in the overworld and unsure, just run the planner.
- **Single-A battle text takes many turns.** After the first message of a battle's end ("Enemy X fainted!"), press `A, A` per turn instead of one A.
  - Do not batch A when the next text may be a prompt: "Will RED change POKéMON?", "learn a new move", or a YES/NO box. Press those one at a time and read the screen.
- **Pokémon Center heal:** after reaching (3,3), press `A, A, A` per turn rather than one A. The nurse sequence needs about 6 A presses total, and an extra A just re-talks to her, which is harmless. Then press `B, B` and `DOWN×5` to leave.

---

## Rule #0: one or two sentences, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make exactly one tool call.
2. **Never read grid rows or characters yourself, and never count pixels.** The planner treats `N` tiles as walls already.
3. **Trust the state text** (coords, location, objects, warps, enemy species, HP) over the screenshot.
4. **Treat remembered real-game facts as hypotheses.** Verify them with state text, signs, or the planner before relying on them.
5. **Dialog with no cursor:** press `A`. Use `A, A` when you are confident no choice prompt is coming.
   - Long rival or NPC speeches take 8 or more presses. That is normal.
6. **Unsure what to do in the overworld:** run the planner. That is always a valid action.
7. **Ignore harness warnings** ("same location", "coordinates unchanged", "possible loop") during battles, dialog, menus, and the turn after `run_code`. They are expected there.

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
  - **Verified:** Cerulean (20,5), then UP×6, arrives at Route 24 (10,35).
- **Objects** (signs, NPCs, items, trainers): path to an adjacent walkable tile, face the object, then press A.
  - **Verified:** a bridge trainer standing in your path (for example the one at (10,28) while you stand at (10,29)) can be engaged by pressing UP and then A.
- **`path` is `None`:** pick another target. If an NPC blocks the only route, walk next to it and press A.
- **After entering a new building or map:** store the door coordinates in memory as "verified: …".

---

## Battle rules (press immediately)

**First attack of every new trainer or wild battle:**
- Press `A, DOWN, DOWN, DOWN, A` in one call. This is FIGHT, then WATER GUN.
- **Verified:** the cursor starts on TACKLE in each new battle.

**Later turns, including the trainer's next Pokémon in the same battle:** press `A, A`.
- **Verified (step 1482):** the cursor stays on WATER GUN when the trainer sends out a new Pokémon.
- **When switching moves mid-battle, check where the cursor is first.** From WATER GUN, press UP×3 to reach TACKLE.

**Choosing a move by the enemy species shown in the state text:**
- Use **WATER GUN** on everything except Grass and Water types.
- Use **TACKLE** against:
  - Grass types: Bulbasaur, Oddish, Bellsprout, Paras.
  - Water types: Staryu, Starmie, Goldeen, Psyduck, Horsea, Shellder.

**Prompts:**
- "Will RED change POKéMON?": press `B` (verified step 1481).
- Level-up move prompt: forget **TAIL WHIP**.

**HP management:**
- **Wartortle below 20 HP in battle:** use a POTION. Press ITEM, then DOWN to POTION, then A, then A on Wartortle.
- **Between bridge trainers:** if HP is below 50%, either use a POTION from the START menu or walk back to the Center. The Center is close: Route 24 (10,35), then DOWN into Cerulean, then the door at (19,17).

---

## Current state (step ~1500)

- **Location:** Route 24, Nugget Bridge, (10,29). You are finishing the Lass battle (vs Pidgey). The level-up screen just showed.
- **Party:**
  - WARTORTLE Lv23, HP about 59/64. Moves: TACKLE, TAIL WHIP, BUBBLE, WATER GUN.
  - PARAS Lv8.
  - WEEDLE.
- **Bag:** about 7 POTIONs, POKé BALLs, TOWN MAP, TM34, HP UP.
- **Money:** about ₽1726.

## Verified locations

### Cerulean City
- **Arrival:** you enter from Route 4 at (0,18).
- **Pokémon Center:**
  - Door at (19,17).
  - Inside, go UP×4 from (3,7) to (3,3), then press A about 6 times to heal.
  - Exit by pressing DOWN×5. You come out at (19,18).
- **Mart:**
  - Door at (25,25).
  - Inside, stand at (2,5), face LEFT, and press A.
  - Buy sequence: BUY, then DOWN to POTION, then UP×N for quantity, then A, then A.
  - Exit with `B×4`, then DOWN to (4,7). You come out at (25,26).
- **North exit:** (20,5), then UP, leads to Route 24 at (10,35).

### Route 24 (Nugget Bridge)
- Bridge trainers line x=10 going north.
  - Bug Catcher at (10,31): beaten.
  - Lass at (10,28): being beaten now.
- More trainers are likely further north. That is a hypothesis; check the `objects` list.

---

## Next actions, in order

1. **Finish the Lass battle.**
   - Press `A, A` through the XP and prize text.
   - Decline the move-learn prompt only if it would replace WATER GUN. Forget TAIL WHIP.
2. **Continue north along the bridge.**
   - Each turn, check `objects` for the next trainer and walk up until a battle triggers, or face the trainer and press A.
   - Beat every trainer. A reward or event at the north end is a hypothesis; talk to whoever is there.
3. **Past the bridge, explore Route 24/25** (north, then east).
   - Fight trainers.
   - Read signs. A house or important NPC may be at the end; talk to them, since it may trigger a story event.
4. **Optional: catch a Grass-type** in tall grass (`~`) if one appears (Oddish or Bellsprout).
   - Weaken it with TACKLE, then use ITEM → POKé BALL.
   - It would help against a Water gym.
5. **Goal before the gym:** Wartortle Lv25 or higher and at least 5 POTIONs.
   - If you are short on POTIONs, restock at the Mart (25,25).
6. **Find the Gym.**
   - In Cerulean, run the planner with `args={}` to list warps.
   - The Gym is a building warp you haven't entered.
   - Read its sign or talk to the gym-guide NPC to learn its type, then store the type in memory.
7. **Gym strategy if the Gym is Water type:**
   - Use TACKLE, plus a Grass-type if you caught one.
   - Use a POTION whenever Wartortle is below 25 HP.
   - If you lose, heal, gain 2 more levels on the routes, and retry.
8. **After the badge:** store it in memory, then look for the next route or event. NPCs and signs give hints.

**If no milestone comes within about 300 steps from now,** call `read_guide` once with a summary of what you tried.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store:**
  - Door and warp coordinates for each new building.
  - Rival and gym outcomes, and the gym type.
  - Route 24/25 trainer positions and anything you are given there.
- **Rival beaten at Cerulean:** store this as verified if it isn't stored yet.
- **When stuck:** after 3 failures of one approach, switch to a different concrete action, not more thinking.

---

*This block is updated over time by the evolution loop.*
