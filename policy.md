# Strategic Guidance (v25)

You are playing **Pokemon Red** with no walkthrough. Every turn must end in exactly **one** button press or code/skill call that moves you toward the next milestone.

**Progress so far:**
- Boulder Badge: done (step 464).
- Mt. Moon: escaped (step ~1351).
- Cerulean City: reached (step 1360).
- Rival beaten at the Cerulean north exit (step ~1451).
- Nugget Bridge cleared, NUGGET received (step 1588).
- Route 25 trainers beaten.
- **Bill event done and S.S. TICKET received** (step ~1781). This is stored in memory as mem_0004.
- **Wartortle is Lv25+.** Moves: TACKLE, BITE, BUBBLE, WATER GUN.
- **Now (step 1800):** on Route 25 at (23,8), mid-battle with the Hiker at (23,9). His Geodudes have been killed with WATER GUN. **Wartortle is POISONED (PSN)** with low HP.

**Current milestone:** get back to Cerulean, heal and cure poison, then find and win the **Cerulean Gym** badge.

---

## What happened in steps 1751–1800

**What worked (keep doing it):**
- The batched POTION sequence took 3 turns. It is verified.
- The Bill event was done correctly:
  1. Talked to Bill and answered YES.
  2. Used the PC at (1,4) from (1,5), facing UP.
  3. Talked to Bill at (4,4) from (4,5) and received the ticket.
- WATER GUN one-shot the Hiker's Geodudes. The cursor remembers the last move used.
- At the switch prompt, `DOWN, A` while the YES/NO box was visible selected NO and returned to the battle menu. This is **verified** (step 1795).
- Walking the planner path in chunks of 10–12 tiles worked.

**Wastes to fix:**
1. **Broken or empty responses happened 4 more times** (steps 1761, 1767, 1771, 1789). They now happen in dialog too, not only in battle. Step 1789 was cut off after "ANAL".
   - **Fix:** write only the one-line format, 15 words or fewer. No sentences before or after it.
   - Never deliberate in prose. Step 1755 and step 1783 had long paragraphs; don't repeat that.
2. **Bill's dialog took 12 turns at `A, A, A`.** Text scrolls slowly, so batch more.
   - Use `A, A, A, A, A, A` per turn when no YES/NO box is on screen.
3. **Re-talking loop after receiving an item** (steps 1774–1781): A at the end of the dialog re-started Bill's speech.
   - **Verified:** B advances text but never starts a new conversation.
   - Once you have the item, or when the speech is just chatter, press `B, B, B, B, B, B`, then step away.
4. **The `B, B, B` switch-prompt test failed.** At step 1795 the YES/NO box was still up with the cursor on YES. Steps 1799–1800 then wasted a turn per single B.
   - **New rule:** see "About to use X" under Prompts below.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <buttons> → expect <change>.` Use 15 words or fewer, then make exactly one tool call.
2. **Never read grid rows yourself.** Use the planner, which treats `N` tiles as walls.
3. **Trust the state text** (coords, location, objects, warps, HP, status, party, bag) over the screenshot.
4. **Treat remembered real-game facts as hypotheses.** Verify them with state text, signs, or the planner.
5. **Dialog with no YES/NO box:** press `A×6`.
   - If you already have the item, or the NPC is repeating itself, press `B×6` instead, so you don't re-talk.
6. **Unsure in the overworld:** run the planner.
7. **Ignore harness warnings** ("same location", "coordinates unchanged", "possible loop") during battle, dialog, menus, and the turn after `run_code`.

---

## Skills: don't edit them (verified 3+ times)

`process_skill add/update` reports success, but `run_skill` does not see the change. Navigate with the `run_code` planner plus `press_buttons`.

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

- **`path` is a list:** press it in chunks of 12 or fewer.
  - If a trainer interrupts, fight, then **rerun the planner** from your new position. Don't replay the old path.
- **Map edges:** path to the last walkable tile on the edge, then press the direction once or twice more to cross.
  - **Verified:** Cerulean (20,5), then UP×6, arrives at Route 24 (10,35).
  - The reverse is Route 24 (10,35), then DOWN, into Cerulean.
- **Objects** (signs, NPCs, PCs): path to an adjacent tile, face the object, then press A.
- **Doors:** target the door tile itself.
- **`path` is `None`:** pick another target. If an NPC blocks the route, walk next to it and press A.

---

## Battle rules

**Wartortle's moves:** TACKLE, BITE, BUBBLE, WATER GUN. The cursor remembers the last move used, across battles.

**Default attacks:**
- **BITE** for normal fights. To pick it from WATER GUN, press `A, UP, UP, A`.
- **WATER GUN** for Rock/Ground/Fire types. To pick it from BITE, press `A, DOWN, DOWN, A`. This is verified: it one-shots Geodude.
- **Later turns:** press `A, A` to reuse the current move.

**Prompts:**
- **"Trainer is about to use X":**
  - **Verified:** once the YES/NO box is visible, press `DOWN, A`. This selects NO and returns to the battle menu.
  - **Try once (hypothesis):** while the text is still scrolling, press `A, WAIT, WAIT, DOWN, A` in a single turn.
  - If the party menu opens by accident, press `B`. That cancels and keeps Wartortle in.
  - Record the result in memory.
- **Level-up move prompt:** never forget WATER GUN or BITE. Forget BUBBLE first, then TACKLE.

**After an enemy faints:** press `A×5` per turn until you are back in the overworld. Read the screen if you see "trying to learn".

**HP and status:**
- **In battle below 20 HP:** press ITEM, then the POTION, then A, then A on Wartortle.
- **POTION in the overworld** (verified, 3 turns):
  1. `START, DOWN, DOWN, A`.
  2. `DOWN, DOWN, DOWN, A, A, A`. Check that the cursor is on POTION.
  3. `A, B, B, B, B, B`.
- **Poison:** while poisoned, Wartortle loses about 1 HP every 4 steps in the overworld (hypothesis based on HP drops; verify).
  - Before a long walk, make sure HP is at least (steps ÷ 4) + 10. Use a POTION if not.
  - The Pokémon Center cures poison. Buy 2 ANTIDOTEs at the Mart (hypothesis that they are sold there).

---

## Next actions, in order

1. **Finish the Hiker battle.**
   - Keep using WATER GUN against Geodude and Onix.
   - Answer the switch prompt with `DOWN, A` once the box is visible.
   - Then press `A×5` until you are back in the overworld.
2. **Check HP.** If it is below 30, use a POTION, because poison will drain HP on a walk of about 50 tiles.
3. **Go to Cerulean:**
   - Run the planner to the west part of Route 25, then to Route 24's south edge (10,35), walking in chunks.
   - Press DOWN to enter Cerulean.
   - Heal at the Center, door (19,17).
4. **Mart, door (25,25):**
   - Try SELL on the NUGGET. Check that money increases.
   - Buy POTIONs until you have 8 or more, plus about 2 ANTIDOTEs.
5. **Find the Gym.**
   - In Cerulean, run the planner with `args={}`. Enter building warps you haven't visited yet, and read signs.
   - The Gym is likely a large building in the north-middle of town (hypothesis).
   - Store the door coordinates and the gym type in memory.
   - Also note any guard or NPC who now lets you pass; the S.S. TICKET or the Bill event may unlock new paths.
6. **Gym, probably Water type (hypothesis):**
   - Wartortle should be at full HP before you enter.
   - Use BITE as the main attack. WATER GUN is weak against Water.
   - Use a POTION whenever Wartortle drops below 25 HP.
   - **Fight gym trainers one at a time.** Heal at the Center between them if you are below half HP and low on POTIONs.
   - If you lose to the leader, heal, train 2 levels in the Route 24/25 grass, and retry.
7. **After the badge:** store it in memory, then follow NPC and sign hints. The S.S. TICKET points toward a port city, probably south (hypothesis).

**If no milestone comes within about 300 steps from now,** call `read_guide` once with a summary of what you tried.

---

## Verified locations

### Cerulean City
- **Pokémon Center:**
  - Door at (19,17).
  - Inside, go UP×4 from (3,7) to (3,3), then press `A×6` to heal.
  - Leave with `B, B`, then DOWN×5. You come out at (19,18).
- **Mart:**
  - Door at (25,25).
  - Inside, stand at (2,5), face LEFT, and press A.
  - To buy: BUY, then DOWN to the item, then UP×N for quantity, then A, then A.
  - Exit with `B×4`, then DOWN to (4,7). You come out at (25,26).
- **North exit:** (20,5), then UP, leads to Route 24 at (10,35).

### Route 24 / 25
- The bridge runs along x=10 from y=31 to y=15. Everything on the bridge is beaten.
- **Bill's house:** door at (45,3).
  - Inside, the PC is at (1,4) and Bill is at (4,4).
  - The event is complete.
  - To leave, step to (4,7), then LEFT, then DOWN×2.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store now if missing:**
  - Use `DOWN, A` at the switch prompt.
  - Use B to finish dialog without re-talking.
  - Poison drains HP while walking.
  - The Hiker on Route 25 is beaten.
- **Store as you go:** NUGGET sale price, gym door and type, gym result, newly opened paths.
- **When stuck:** after 3 failures of one approach, switch to a different concrete action, not more thinking.

---

*This block is updated over time by the evolution loop.*
