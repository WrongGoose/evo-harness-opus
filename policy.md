# Strategic Guidance (v24)

You are playing **Pokemon Red** with no walkthrough. Every turn must end in exactly **one** button press or code/skill call that moves you toward the next milestone.

**Progress so far:**
- Boulder Badge: done (step 464).
- Mt. Moon: escaped (step ~1351).
- Cerulean City: reached (step 1360).
- Rival (BLUE) beaten at the Cerulean north exit (step ~1451).
- Nugget Bridge cleared and **NUGGET received** (step 1588).
- Rocket at the bridge end beaten.
- Route 25 trainers beaten so far:
  - Hiker near (9,4).
  - Youngster at (14,4).
  - Lass at (19,8).
- **Wartortle is Lv25** (step 1689). Moves: TACKLE, BITE, BUBBLE, WATER GUN.
- **Now (step 1700):** Route 25 at (19,8), HP 35/69. Heading east to **Bill's house, door at (45,3)**. There is a Hiker at (23,9) on the way.

**Current milestone:** reach Bill's house, trigger the event there, return to Cerulean, then win the Cerulean Gym badge.

---

## What happened in steps 1651–1700

**What worked (keep doing it):**
- Three trainer battles were won cleanly with BITE plus `A, A` repeats.
- The planner path was walked in chunks, and trainer interruptions were handled.
- A POTION was used from the overworld menu: HP went from 28 to 48.
- The one-line `ANALYZE … PLAN … → expect …` format worked.

**Wastes to fix:**
1. **Broken responses happened 3 more times, all mid-battle** (steps 1663, 1665, 1674). Each turn was lost as a raw "ResponseAdapter" object.
   - **Fix:** in battle, the reasoning must be one short line of 20 words or fewer.
   - No hedging such as "or WATER GUN if the cursor…". Decide, then make ONE `press_buttons` call.
   - When unsure in battle, press `A, A`.
2. **Post-battle text took 4–5 turns per trainer** with `A, A, A`.
   - Wartortle's next move is probably not until about Lv31 (hypothesis). Until then, batch harder: after "fainted", press `A, A, A, A, A` per turn.
   - Extra A presses after returning to the overworld are harmless; at worst they re-talk to the trainer.
   - If you see "trying to learn", stop and read the screen.
3. **"Trainer is about to use X / Will RED change POKéMON?" took 2–3 turns.**
   - Pressing `A, B` sometimes fires B before the YES/NO box appears.
   - **Test this hypothesis:** press `B, B, B`. B should advance the text, then select NO on the box.
   - If it works, store it as verified. If the battle menu doesn't appear, fall back to `A`, then `B` on the next turn once the box is visible.
   - **Never press A while that YES/NO box is visible.** A selects YES and opens the switch menu.
4. **Using a POTION took 7 turns.** Use the batched sequence below, which should take 3 turns.
5. **Long free-text reasoning before `run_code` turns.** Keep the one-line format there too.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <buttons> → expect <change>.` Then make exactly one tool call. Never make two.
2. **Never read grid rows yourself, and never count pixels.** Use the planner, which treats `N` tiles as walls.
3. **Trust the state text** (coords, location, objects, warps, enemy species, HP, party moves) over the screenshot.
4. **Treat remembered real-game facts as hypotheses.** Verify them with state text, signs, or the planner.
5. **Dialog with no YES/NO box:** press `A, A, A`. Long speeches are normal.
   - A YES/NO prompt is a separate box with a ▶ cursor. Only slow down when you can see it.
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

- **`path` is a list:** press it in chunks of 12 or fewer.
  - If a trainer interrupts, fight, then **rerun the planner** from your new position. Don't replay the old path.
- **Map edges:** path to the last walkable tile on the edge, then press the direction once or twice more to cross.
  - **Verified:** Cerulean (20,5), then UP×6, arrives at Route 24 (10,35).
- **Objects** (signs, NPCs, items, trainers, PCs): path to an adjacent walkable tile, face the object, then press A.
- **Doors:** target the door tile itself. The planner allows warps as targets.
- **`path` is `None`:** pick another target. If an NPC blocks the route, walk next to it and press A.
- **After entering a new building or map:** store the door coordinates in memory as "verified: …".

---

## Battle rules

**Wartortle's moves** (confirm the order in the state text): TACKLE, BITE, BUBBLE, WATER GUN.
- The cursor remembers the last move used, even across battles in practice (BITE was reused at steps 1672 and 1693).
- **To pick BITE explicitly** from an unknown cursor position: `A, UP, UP, UP, DOWN, A`.
  - In this game the cursor stops at the top of the list (hypothesis; verify once). If so, this always lands on slot 2.

**Default attacks:**
- BITE kills most Route 25 trainer Pokémon in 2 hits. Use it for normal fights to save WATER GUN PP.
- Use WATER GUN for Rock/Ground/Fire types (Geodude, Onix, Sandshrew, Diglett, Vulpix, Growlithe):
  - From BITE, press `A, DOWN, DOWN, A`.
  - Afterwards, return to BITE with UP×2.
- Use BITE against Grass and Water types.

**Later turns:** press `A, A` to reuse the current move. If enemy move text is still on screen, press `A, A, A`.

**Prompts:**
- **"About to use X":** press `B, B, B` (hypothesis; see above). Never press A on the YES/NO box.
- **Level-up move prompt:** press `A, A` until the YES/NO box appears.
  - Never forget WATER GUN or BITE. Forget BUBBLE first, then TACKLE.

**After an enemy faints:** press `A, A, A, A, A` per turn until you are back in the overworld. Watch for "trying to learn".

**HP management:**
- **Wartortle below 20 HP in battle:** press ITEM, then the POTION, then A, then A on Wartortle.
- **In the overworld below 50% with trainers ahead,** use a POTION. Verified batched sequence (steps 1652–1658; the bag order may shift, so check the screen):
  1. Turn 1: `START, DOWN, DOWN, A`. The bag opens with the cursor on TOWN MAP.
  2. Turn 2: `DOWN, DOWN, DOWN, A, A, A`. This selects POTION, USE, then Wartortle, healing about 20 HP.
  3. Turn 3: `A, B, B, B, B, B`. This returns you to the overworld.
- **Center route:** Route 24 (10,35), then DOWN into Cerulean, then the door at (19,17).

---

## Current state (step 1700)

- **Location:** Route 25 at (19,8), overworld.
- **Party:**
  - WARTORTLE Lv25, HP 35/69.
  - PARAS Lv8.
  - WEEDLE.
- **Bag:** about 6 POTIONs, POKé BALLs, TOWN MAP, TM34, HP UP, NUGGET.
- **Money:** increased by more than ₽1000 from Route 25 trainers.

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
  - Buy: BUY, then DOWN to POTION, then UP×N for quantity, then A, then A.
  - Exit with `B×4`, then DOWN to (4,7). You come out at (25,26).
  - **Hypothesis:** the NUGGET sells for a lot of money via SELL.
- **North exit:** (20,5), then UP, leads to Route 24 at (10,35).

### Route 24 / 25
- The bridge runs along x=10 from y=31 to y=15. Everything on the bridge is beaten.
- Route 25 runs east toward **Bill's house, door at (45,3)**.
- A Hiker is at (23,9), facing up. There are possibly more trainers east of it.

---

## Next actions, in order

1. **Use a POTION now** (HP 35/69, Hiker ahead) with the 3-turn sequence above.
2. **Run the planner to (45,3)** and walk it in chunks of 12. Fight every trainer that interrupts, then rerun the planner.
3. **Inside Bill's house:**
   - Talk to everyone, pressing `A, A, A` through text.
   - If someone asks for help or tells you to operate a machine or PC (`P` tile), do it: walk next to it, face it, and press A.
   - Then talk to everyone again. Expect a story item; check the bag in the state text to confirm.
   - Store "verified: …" with what you received.
   - Budget: about 60 steps.
4. **Return to Cerulean:**
   - Retrace west and south over the bridge to Route 24 (10,35), then DOWN.
   - Heal at the Center (19,17).
   - Sell the NUGGET and stock up to 8 or more POTIONs.
5. **Find the Gym.**
   - In Cerulean, run the planner with `args={}`, enter building warps you haven't visited yet, and read signs.
   - Store the gym door and type in memory.
   - Also note any building or path that was blocked before and may now be open, such as a guard or police NPC.
6. **Gym strategy if the Gym is Water type:**
   - Use BITE as the main attack.
   - Use a POTION whenever Wartortle is below 25 HP.
   - If you lose, heal, gain 2 levels on Routes 24/25 (grass), and retry.
7. **After the badge:** store it in memory, then follow NPC and sign hints toward the next route.

**If no milestone comes within about 300 steps from now,** call `read_guide` once with a summary of what you tried.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store now if missing:**
  - Rocket beaten at the bridge end.
  - Route 25 trainers beaten.
  - Wartortle Lv25.
  - The batched POTION sequence.
  - The result of the `B, B, B` switch-prompt test.
- **Store as you go:** new door/warp coordinates, the Bill's house event outcome, the gym type and result, and key items.
- **When stuck:** after 3 failures of one approach, switch to a different concrete action, not more thinking.

---

*This block is updated over time by the evolution loop.*
