# Strategic Guidance (v23)

You are playing **Pokemon Red** with no walkthrough. Every turn must end in exactly **one** button press or code/skill call that moves you toward the next milestone.

**Progress so far:**
- Boulder Badge: done (step 464).
- Mt. Moon: escaped (step ~1351).
- Cerulean City: reached (step 1360).
- Rival (BLUE) beaten at the Cerulean north exit (step ~1451).
- Nugget Bridge (Route 24): all 5 bridge trainers beaten (steps 1495–1581).
- **NUGGET received** at the north end of the bridge (step 1588).
- **Wartortle is Lv24 and learned BITE**, which replaced TAIL WHIP (step 1578).
- **Now (step 1600):** a Team Rocket member at the bridge's north end is giving a recruitment speech at (10,15). A battle against him is expected to follow.

**Current milestone:** beat the Rocket, explore Route 24/25 north and east (trainers, plus the house at the end), then win the Cerulean Gym badge.

---

## What happened in steps 1551–1600

**What worked:**
- Bridge trainers were engaged correctly. For example: RIGHT, UP×3, then A on the trainer at (11,19).
- The first-attack combo was used: `A, DOWN, DOWN, DOWN, A`.
- The move-learn flow was handled correctly: YES, then DOWN, then A to forget TAIL WHIP.
- Keep the one-line `ANALYZE … PLAN … → expect …` format.

**Wastes to fix:**
1. **Broken responses happened 3 more times**: steps 1584, 1589 and 1595. Each logged as a raw "ResponseAdapter" object or a bare "tool_calls", so the turn was lost.
   - They happened on dialog turns where the reasoning got longer or more hesitant.
   - **Fix:** keep the reasoning to one line, then make exactly ONE `press_buttons` call. Never put two tool calls in one turn (step 1567 combined `complete_direct_objective` with `press_buttons`; don't).
   - If you are unsure during dialog, press `A`. That is always valid.
2. **The Rocket speech took more than 12 turns of single A presses.** The move-learn sequence took 11 turns.
   - A **YES/NO prompt is a visible separate box with a ▶ cursor** on the screen. If you can't see that box, there is no choice to make.
   - Text without that box is safe to batch: press `A, A, A` per turn.
   - Only press a single A when the box is visible, or when the previous text literally ended with a question mark *and* you can't tell whether a box is showing.
3. **Battle-end text** ("fainted", XP, "defeated", prize): press `A, A, A` per turn.
   - Exception: when a level-up just happened, a move-learn may follow. Press `A, A` and read the screen.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <buttons> → expect <change>.` Then make exactly one tool call.
2. **Never read grid rows yourself, and never count pixels.** Use the planner, which treats `N` tiles as walls.
3. **Trust the state text** (coords, location, objects, warps, enemy species, HP, party moves) over the screenshot.
4. **Treat remembered real-game facts as hypotheses.** Verify them with state text, signs, or the planner.
5. **Dialog with no YES/NO box:** press `A, A, A`. Long speeches are normal.
6. **Unsure in the overworld:** run the planner.
7. **Ignore harness warnings** ("same location", "coordinates unchanged", "possible loop") during battle, dialog, menus, and the turn after `run_code`.

---

## Skills: don't edit them (verified 3+ times)

`process_skill add/update` reports success, but `run_skill` does not see the change. Do not add or update skills. Navigate with the `run_code` planner plus `press_buttons`.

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
- **Unknown destination** (for example the far end of a route): target the farthest walkable tile in the direction you want, or an edge tile.
- **`path` is `None`:** pick another target. If an NPC blocks the route, walk next to it and press A.
- **After entering a new building or map:** store the door coordinates in memory as "verified: …".

---

## Battle rules

**Wartortle's moves now** (confirm the order in the party moves in the state text): TACKLE, BITE, BUBBLE, WATER GUN.
- The cursor starts on slot 1 in each new battle.
- From slot 1, press DOWN×1 for BITE or DOWN×3 for WATER GUN.

**First attack of every new battle:**
- WATER GUN: `A, DOWN, DOWN, DOWN, A`.
- BITE: `A, DOWN, A`.

**Later turns:** press `A, A`. The cursor stays on the last move used (verified step 1482).
- To switch moves, count from the current slot. For example, WATER GUN to BITE is UP×2.

**Choosing a move by enemy species:**
- **WATER GUN:** everything except Grass and Water types.
- **BITE** (stronger than TACKLE):
  - Grass types: Bulbasaur, Oddish, Bellsprout, Paras.
  - Water types: Staryu, Starmie, Goldeen, Psyduck, Horsea, Shellder.

**Prompts:**
- "Will RED change POKéMON?": press `B`.
- Level-up move prompt:
  - Press `A, A` through the text until the YES/NO box appears.
  - Never forget WATER GUN or BITE. Forget BUBBLE first, then TACKLE.

**HP management:**
- **Wartortle below 20 HP in battle:** press ITEM, then DOWN to POTION, then A, then A on Wartortle.
- **Between fights:** if HP is below 50%, use a POTION from the START menu or go back to the Center.
  - Route to the Center: Route 24 (10,35), then DOWN into Cerulean, then the door at (19,17).

---

## Current state (step 1600)

- **Location:** Route 24 at (10,15). This is the end of Nugget Bridge, in the Rocket recruitment dialog.
- **Party:**
  - WARTORTLE Lv24, HP 45/66. Moves: TACKLE, BITE, BUBBLE, WATER GUN.
  - PARAS Lv8.
  - WEEDLE.
- **Bag:** about 7 POTIONs, POKé BALLs, TOWN MAP, TM34, HP UP, **NUGGET**.

## Verified locations

### Cerulean City
- **Arrival:** you enter from Route 4 at (0,18).
- **Pokémon Center:**
  - Door at (19,17).
  - Inside, go UP×4 from (3,7) to (3,3), then press `A, A, A` twice to heal.
  - Leave with `B, B`, then DOWN×5. You come out at (19,18).
- **Mart:**
  - Door at (25,25).
  - Inside, stand at (2,5), face LEFT, and press A.
  - Buy sequence: BUY, then DOWN to POTION, then UP×N for quantity, then A, then A.
  - Exit with `B×4`, then DOWN to (4,7). You come out at (25,26).
  - **Hypothesis:** the NUGGET sells for a lot of money via SELL. Do this if you need POTIONs.
- **North exit:** (20,5), then UP, leads to Route 24 at (10,35).

### Route 24
- The bridge runs along x=10 from y=31 to y=15. All bridge trainers are beaten.
- The NUGGET giver / Rocket is at the north end.

---

## Next actions, in order

1. **Finish the Rocket dialog.**
   - Press `A, A, A` per turn until either a battle starts or a YES/NO box appears.
   - If a YES/NO box appears, pick NO. Either answer is fine.
2. **Beat the Rocket.** Use WATER GUN, which suits likely enemies such as Ekans or Zubat. That is a hypothesis; check the species in the state text.
   - Store "verified: beat Rocket at Nugget Bridge end" in memory.
3. **Heal if HP is below 50%.** Use a POTION from START → ITEM, which is faster than walking back.
4. **Explore north, then east (Route 24 → Route 25).**
   - Beat trainers on the way for XP.
   - Read signs.
   - At the end there is likely a house (hypothesis). Enter it and talk to everyone inside, pressing `A, A, A` through dialog.
   - This may trigger a story event or item; store it in memory.
   - Limit: about 200 steps for this leg.
5. **Return to Cerulean and heal at the Center (19,17).** Restock POTIONs to at least 5 if needed (sell the NUGGET).
6. **Find the Gym.**
   - In Cerulean, run the planner with `args={}` and pick a building warp you haven't entered.
   - Read its sign or talk to the guide to learn the gym type. Store the type in memory.
7. **Gym strategy if the Gym is Water type:**
   - Use BITE as the main attack.
   - Use a POTION whenever Wartortle is below 25 HP.
   - If you lose, heal, gain 2 levels on Route 24/25, and retry.
8. **After the badge:** store it in memory, then follow NPC and sign hints toward the next route.

**If no milestone comes within about 300 steps from now,** call `read_guide` once with a summary of what you tried.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store now if missing:**
  - Rival beaten at Cerulean.
  - Nugget Bridge cleared and NUGGET received.
  - Wartortle learned BITE (slot 2).
- **Store as you go:** new door/warp coordinates, the gym type and outcome, and any key items or NPC events.
- **When stuck:** after 3 failures of one approach, switch to a different concrete action, not more thinking.

---

*This block is updated over time by the evolution loop.*
