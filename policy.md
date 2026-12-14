# Strategic Guidance (v49)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **never verified**.
  - Rainbow: Erika beaten at ~3750.
- **Rocket Hideout:** Giovanni was beaten around step 4050.
- **SILPH SCOPE is held.** Verified indirectly: ghosts in the Tower show up as "GASTLY", so they can be identified.
- **Rival:** beaten on Pokémon Tower 2F, around step 4150.
- **Team:**
  - **BLASTOISE Lv40**, max HP **126**.
  - Moves: TACKLE (slot 1), BITE (slot 2), BUBBLEBEAM (slot 3), plus a 4th.
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01 CUT, TM01, TM21, LIFT KEY, SILPH SCOPE.
- **Healing items:** a few POTIONs, about 2 SUPER POTIONs, PARLYZ HEAL ×3, AWAKENING ×2. The state's item list is the truth.
- **Step 4200:**
  - Position: Pokémon Tower **6F** at (15,5), with HP 99/126.
  - The Channeler at (15,5) area is beaten.
  - Target: the stairs to 7F at **(9,16)**.
  - The planner said **unreachable** for that target. A Poké Ball item at (6,8) is the likely blocker; see "When `reachable` is false" below.
- **Current milestone:** reach 7F, beat the Rockets, rescue Mr. Fuji, and get a new key item (hypothesis: POKé FLUTE).

---

## What worked in steps 4151–4200 (keep doing it)

- **Planner and then one chunk** climbed four floors in about 35 turns. Each floor took about 3 turns.
- **The 5F purified zone healed fully.** Standing on (11,9) on 5F restored HP 59→123. This is verified.
- **BUBBLEBEAM one-shots Channeler Gastly.**
- **The move cursor is remembered within a battle.** Step 4165 reused it on BUBBLEBEAM.
- **At "Will RED change POKéMON?", `DOWN, A` = NO works.** This is verified.
- **Wild battle RUN works.** Sequence: `A`, then `DOWN, RIGHT, A`, then `A`.

## What wasted steps (fix these)

1. **Seven empty or malformed turns.** They happened at 4155, 4159, 4173, 4180, 4198, 4199 and 4200, and are logged as "ResponseAdapter" or "tool_calls" with no action.
   - **Every one followed long reasoning or map-tracing.**
   - **Rule:** write at most 30 words, then make the call.
   - If you notice yourself tracing rows or tiles, STOP and call the planner, or press `["A"]` / `["B"]`.
2. **Hand-reading the map when the planner said unreachable (4187, 4199).** Use the `blockers` output of the planner instead. It now lists the items and NPCs that seal off your target.
3. **TACKLE used on Gastly (4190).**
   - Step 4190 sent `A, FIGHT…, DOWN, DOWN, A` while text was still showing. The first A was eaten by the text, so the cursor landed on TACKLE.
   - **Verified: Normal moves do NOT affect Ghosts.**
   - **Rule:** never combine text-advance and move selection in one press. Choose a move only when the battle menu (FIGHT/PKMN/ITEM/RUN) is visible on screen.
4. **Battle text pressed one `A` per turn.** Steps 4160–4170 took 11 turns for one 2-Pokémon battle.
   - **Rule:** use `A×3` for battle text.
   - If you land on "Will RED change POKéMON?", press `DOWN, A`.
   - If you land on the party screen, press `B` once. Either way it costs only 1 extra turn, which is cheaper than single presses.

---

## Plan from here

1. **Reach the 7F stairs from 6F (9,16).**
   1. Run the planner (the updated code below) to (9,16).
   2. If it is unreachable, read `blockers`. For an item ball:
      1. Run the planner to the listed stand tile.
      2. Press the face direction and then `A`.
      3. Press `B×4` to close the text.
      4. Check that the item list grew.
      5. Re-plan to (9,16).
   3. If the only blocker is an unbeaten Channeler, walk into her line of sight or talk to her.
2. **Ghost Marowak (hypothesis).**
   - Near the 6F→7F stairs, a ghost that is identified as MAROWAK may block the way. You probably cannot run from it.
   - Use **BUBBLEBEAM**, which is strong against Ground.
   - Heal if HP drops below 55.
   - Store the result.
3. **7F.**
   - Expect Rocket grunts, then Mr. Fuji.
   - Fight the grunts with BUBBLEBEAM. Use BITE on Psychic types.
   - Talk to Fuji and press `A×6`.
   - Expect to be warped to Fuji's house in Lavender. Talk to everyone there.
   - **Watch the item list for a new key item (POKé FLUTE?).** Store it as "verified: …".
4. **Healing while in the Tower:**
   - The 5F purified zone at (11,9) heals fully. To get there, take the 6F stairs at (18,9) down to 5F.
   - The other option is the Lavender Center at (3,5).
5. **After Fuji:**
   - On a calm turn, check badges: START → TRAINER CARD.
   - If the Thunder Badge is missing, go to the Vermilion Gym at (12,19).
   - Otherwise, a POKé FLUTE probably wakes the sleeping Pokémon that blocks a route (hypothesis). Look for an NPC or blocker you could not pass before, and try the flute next to it.
   - Use `read_guide` only if there is no milestone by about step 4950.
6. **If you white out:**
   - Press `A×6`, then `B×4`.
   - Store "verified: whiteout → <place>".
   - Heal, then return using the stored routes.

---

## Navigation: planner (USE THIS for any route of 3+ tiles)

**Turn 1:** call `run_code` with the code below, with `args={"x":X,"y":Y}`. It prints the path and the predicted end position of each move. It presses nothing.

**Turn 2:** call `press_buttons` with the first chunk of `path`. Copy it exactly.
- Normal floors: up to 16 buttons.
- Spinner floors: at most 8.
- **End the chunk right after a ledge move.**

**Turn 3:** compare your position with `pos_after[chunk_len-1]`.

| Position after the chunk | Next turn |
|---|---|
| Matches | Press the next chunk. |
| Different | Re-run the planner. No analysis. |
| Unchanged | A barrier, gate or trainer is blocking you. Talk to nearby unbeaten trainers or NPCs, then re-plan. |
| Stopped early, with dialog | A trainer spotted you. Press `A×3` per turn, battle, then re-plan. |

```python
from collections import deque
d = tools['get_map_data'](); g = d['grid']
sx, sy = d['player']['x'], d['player']['y']
H = len(g)
warps = {(w['x'], w['y']) for w in d.get('warps', [])}
objs = {(o['x'], o['y']) for o in d.get('objects', []) if 'x' in o and 'y' in o}
T = (args.get('x'), args.get('y'))
spin = args.get('spin', 'HIDEOUT' in str(d.get('location','')).upper().replace(' ',''))
M = {'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
AR = {'↑':(0,-1),'↓':(0,1),'←':(-1,0),'→':(1,0)}
def tile(x,y):
    if y<0 or y>=H or x<0 or x>=len(g[y]): return '#'
    return g[y][x]
def free(x,y):
    if (x,y)==T or (x,y) in warps: return True
    if (x,y) in objs: return False
    return tile(x,y) in '.~DI*' or (spin and tile(x,y) in AR)
def step(x,y,dx,dy):
    nx,ny=x+dx,y+dy; c=tile(nx,ny)
    if not spin:
        if (nx,ny)==T or (nx,ny) in warps: return (nx,ny)
        if (nx,ny) in objs: return None
        if c in '.~DI' or (c=='↓' and dy==1) or (c=='←' and dx==-1) or (c=='→' and dx==1): return (nx,ny)
        return None
    if not free(nx,ny): return None
    x,y=nx,ny; seen=set()
    while tile(x,y) in AR and (x,y) not in seen:
        seen.add((x,y)); ddx,ddy=AR[tile(x,y)]
        while True:
            if tile(x,y)=='*' or (x,y) in warps: break
            if tile(x,y) in AR: ddx,ddy=AR[tile(x,y)]
            if not free(x+ddx,y+ddy): break
            x,y=x+ddx,y+ddy
        break
    return (x,y)
prev={(sx,sy):None}; q=deque([(sx,sy)])
while q:
    x,y=q.popleft()
    if (x,y)!=(sx,sy) and ((x,y) in warps or (x,y)==T): continue
    for b,(dx,dy) in M.items():
        n=step(x,y,dx,dy)
        if n and n not in prev:
            prev[n]=((x,y),b); q.append(n)
p=None; pos=[]
if T in prev:
    p=[]; n=T
    while prev[n] is not None:
        pr,b=prev[n]; p.append(b); pos.append(n); n=pr
    p=p[::-1]; pos=pos[::-1]
result={'pos':[sx,sy],'spin':spin,'reachable':p is not None,'path':p,'pos_after':pos}
if p is None:
    names={(o['x'],o['y']):str(o.get('name',o.get('sprite','?'))) for o in d.get('objects',[]) if 'x' in o and 'y' in o}
    cands=set(objs)|{(x,y) for y in range(H) for x in range(len(g[y])) if g[y][x] in 'ON'}
    bl=[]
    for (ox,oy) in cands:
        for b,(dx,dy) in M.items():
            st=(ox-dx,oy-dy)
            if st in prev:
                bl.append({'obj':(ox,oy),'name':names.get((ox,oy),tile(ox,oy)),'stand':st,'face':b}); break
    result['blockers']=bl
print(result)
```

**When `reachable` is false:**
1. Look at `blockers`. Each entry gives an object you can reach, the `stand` tile and the `face` direction.
2. Item balls (`O`, or names containing BALL) can be picked up to clear the path:
   1. Plan to `stand`.
   2. Press `face`, then `A`.
   3. Press `B×4`.
   4. Re-plan.
3. Unbeaten trainers: talk to them and battle.
4. Otherwise try a tile next to the target, or another warp.
5. **Never trace rows by hand.**

**Warnings:** the "Same location as 2 steps ago" warning after a `run_code` turn is expected. Ignore it.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons or planner target> → expect <change>.` Then make exactly **one** call.
2. **Banned:**
   - reasoning over 30 words,
   - reading map rows or counting tiles,
   - explaining why a prediction diverged,
   - parallel calls,
   - text after the call,
   - **empty or malformed calls**,
   - calling `goto`, `nav2`, `skill_0001` or any skill that returned "not found".
3. **Defaults when unsure:**
   - Battle or dialog: `["A"]`.
   - Overworld: the planner.
   - Menu: `["B"]`.
4. **Blocked move:**
   - Shift one tile perpendicular and try again.
   - If the whole chunk did nothing, look for an unbeaten trainer nearby.
   - After 3 failures, change approach.
5. **Trust the state text** (HP, item list, coordinates) over your beliefs.
6. **Dialog:**
   - Speeches: `A×6`.
   - Battle text: `A×3`.
   - After receiving an item: `B×6`.
7. **Ignore** the "coordinates unchanged" and "possible loop" warnings during battles, dialog and menus.
8. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Battle rules (one `press_buttons` per turn, at most 6 buttons)

### Wild battles: run
- Press `A`, then `DOWN, RIGHT, A`, then `A`.
- If you "can't escape", press `A` and try RUN again.

### Trainer battles

**Moves:**

| Foe | Move |
|---|---|
| Ghost (Gastly, Haunter, ghost Marowak) | **BUBBLEBEAM** (slot 3) only. **Verified: TACKLE does nothing to Ghosts.** |
| Rock, Ground, Fire or Poison | **BUBBLEBEAM**. Also the default for anything else. |
| Grass, Water or Psychic | **BITE** (slot 2) |

- "Missed" is just bad luck. Press `A×3` and use the same move again.

**Move cursor:**
- **Choose a move only when the FIGHT/PKMN/ITEM/RUN menu is on screen.** Never prefix move inputs with text-advance A's.
- At the **start of each new battle** the cursor is on TACKLE:
  - BUBBLEBEAM is `A, DOWN, DOWN, A`.
  - BITE is `A, DOWN, A`.
- Within a battle the cursor is remembered. Read it on screen before pressing.
- After using an ITEM, press `UP` to get back to FIGHT.

**After a foe faints:**
- Press `A×3`.
- At "Will RED change POKéMON?", press `DOWN, A` to answer NO (verified).

**Status:**
- SLP → AWAKENING.
- PAR → PARLYZ HEAL. Cure on the very next turn.
- PSN: heal HP and cure it at a Pokémon Center.

**In-battle item use (verified):**
1. Press `DOWN, A` to open ITEM.
2. Scroll to the item.
3. Press `A` on the item, then `A` on Blastoise.

**Out-of-battle item use (verified):**
1. Press `START`.
2. Go to ITEM.
3. Scroll to the potion.
4. Press `A, A, A, A`.
5. Press `B, B, B`.

**After a battle:**
1. Press `A×6`.
2. If HP < 65, or for SLP/PAR, use an item.

**Evolution and level-up stat boxes:** press `A`.

**Move-learn prompt:** never forget BITE or BUBBLEBEAM. Forgetting TACKLE is fine.

### HP thresholds (max 126)

| Situation | Heal below |
|---|---|
| Wild battle | 35 |
| Trainer | 60 |
| Boss or ghost Marowak | 55 in battle; start above 100 |

---

## Verified locations and routes

**Celadon → Lavender:**
1. Celadon east edge (row 10) → Route 7 (0,2).
2. Gate building → stairs (4,4) → Underground Path.
3. Walk along row 4, then row 2, to the exit at (47,2).
4. Route 8 building: walk DOWN to the exit.
5. Route 8 (13,4) → east edge at row 8 → Lavender (0,8).
6. Lavender: UP×2, then RIGHT×14 along row 6 to (14,6), then UP into the Tower.

**Lavender Town:**
- Center (3,5).
- West exit (0,7–8) → Route 8.
- Tower door is UP from (14,6).

**Pokémon Tower (stairs):**

| Floor | Arrive at | Stairs up |
|---|---|---|
| 1F | (10,17) | (18,9) |
| 2F | — | near (3,9) |
| 3F | — | (18,9) |
| 4F | (18,9) | (3,9), reached from (4,11) by `UP, LEFT, UP` |
| 5F | (3,9) | (18,9) |
| 6F | (18,9) | (9,16), but blocked: see `blockers` |

- **5F purified zone:** (11,9) heals fully.
- Wild Gastly appear on 5F.

**Celadon:**
- **Doors:**
  - Pokémon Center door (41,9).
  - Game Corner door (28,19).
  - The east edge at row 10 leads to Route 7.
- **Mart 2F clerk:** stand at (5,5), face UP, press A. SUPER POTION ¥700.

**Rocket Hideout:**
- Entrance: the poster at (9,4), faced from (9,5).
- B3F stairs (19,18) lead to B4F (19,10).

**Other cities:**
- **Cerulean City:** Center (19,17), Mart (25,25).
- **Vermilion City:** Gym (12,19).

## Verified procedures

**Pokémon Center:**
1. Press `UP×4` from the door.
2. Press `A×8`.
3. Press `B×4`.
4. Press `DOWN×5` to leave.

**CUT:**
1. Face the tree and press `START`.
2. Go to POKéMON, then PARAS, then press `A, A`.
3. Press `A×3` to clear the text.

**Cursors:** START, party, bag and shop cursors remember their last position. Read the screen before pressing.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **What to store now, on calm turns:**
  - the Tower stairs table,
  - the 5F heal tile,
  - "Ghosts immune to Normal",
  - "DOWN,A = NO at switch prompt",
  - the Celadon→Lavender route,
  - whatever the 6F blocker turns out to be,
  - Fuji's reward.
- Store at most one memory call per calm turn. Never do it in the middle of a battle.
- **When stuck:** after 3 identical failures, change the action.

---

*This block is updated over time by the evolution loop.*
