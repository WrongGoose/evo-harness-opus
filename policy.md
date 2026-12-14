# Strategic Guidance (v52)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **never verified**.
  - Rainbow: Erika beaten at ~3750.
- **Story done:**
  - Giovanni at the Rocket Hideout (~4050).
  - Pokémon Tower (~4300).
  - POKé FLUTE received (verified at step 4460).
  - **Route 12 Snorlax woken, beaten and gone (step ~4490).**
- **Team:**
  - **BLASTOISE Lv40+**, max HP **126**.
  - Moves, in slot order: 1 TACKLE, 2 BITE, 3 BUBBLEBEAM, 4 WATER GUN.
  - Paras knows CUT.
- **Key items (verified):** S.S. TICKET, HM01, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs.
- **Step 4500:**
  - Route 12 at (14,73), HP 73/126.
  - In a trainer battle with a **ROCKER** (Voltorb fainted, more Pokémon may follow).
- **Current milestone:** reach **Fuchsia City** and win the 5th badge.
  - Expected route (a hypothesis until each warp or connection is seen): Route 12 south → Route 13 (west) → Route 14 → Route 15 (west) → Fuchsia.

---

## Lessons from steps 4451–4500

1. **The bag is long, and key items are at the bottom.**
   - The first screen shows only about 4 rows (TOWN MAP, POKé BALL, TMs…).
   - SILPH SCOPE and POKé FLUTE sit just above CANCEL.
   - To find an item, scroll `DOWN×20` and read every row before concluding "I don't have it".
   - Ten steps (4451–4460) were wasted wondering about this.
   - The bag cursor is remembered: next time START, A opens the bag on the last row used, and UP reaches the flute.
2. **Snorlax procedure (verified):**
   - Stand at (10,61) facing DOWN.
   - Press `START, A` to open the bag (cursor at CANCEL), then `UP, A, A` → "played the POKé FLUTE".
   - Press `A` through the text until the battle starts.
   - BUBBLEBEAM did 62 damage per hit plus a crit, so 2 turns were enough.
   - After the battle Snorlax "returned to the mountains" and its tile is free.
3. **Route 12 gate (verified):**
   - Lavender south exit → Route 12 (9,0).
   - Walk to the gate warp (10,15) and press `DOWN` → Gate 1F (4,0).
   - Press `DOWN×8` → Route 12 (10,22).
   - Target the warp tile itself with the planner; warps are allowed as endpoints.
4. **Chunked planner paths worked perfectly.**
   - Five chunks each landed exactly on `pos_after`.
   - A trainer interruption was handled correctly.
5. **Wasted steps 4492–4494: three turns of free-text guessing about where Route 13 connects.**
   - Instead, run the planner with `edge` (see below) in **one** turn and walk.
6. **Malformed or truncated turns (4461, 4472, 4476)** came out as `ResponseAdapter`/"ANALY" with no valid call. Keep to the one-line format. Short reasoning prevents these.

---

## Text batching (one turn each)

| Screen shows | Press |
|---|---|
| Trainer pre-battle speech | `A×6` |
| "X wants to fight" / "Go! BLASTOISE!" | `A, A, A` (stop at the menu) |
| FIGHT menu, cursor already on the wanted move | `A, A` |
| "Foe X fainted!" in a trainer battle | `A×3`, then read the screen (the next foe or the victory text) |
| "Foe X fainted!" in a wild battle | `A×6` |
| "about to use X" / "change POKéMON?" | `A`, then next turn `DOWN, A` (or test `A, B, B` once and store the result) |
| **"RED defeated …" / prize / post-battle speech** | **`A×10`** |
| NPC or story speech | `A×8`, then `B×4` if an item was received |

**Move-learn prompt:**
- Never forget BUBBLEBEAM or BITE.
- Forgetting TACKLE (slot 1) is fine.

---

## Plan from here

1. **Finish the ROCKER battle** using the table, then press `A×10` on the victory text.
2. **If HP is below 60**, use a SUPER POTION out of battle before moving on.
3. **Continue south on Route 12.**
   - Run the planner with `{"edge":"south"}`.
   - If that is unreachable, use `{"edge":"west","ymin":63}`, because Route 13 is expected to join at the lower west.
   - Check `data['connections']` once to confirm. Do not reason over map rows.
4. **When the planner reaches an edge tile, press that direction once.**
   - Expect the location name to change.
   - Store "verified: Route12 → <map> via <edge> at (x,y)".
5. **Follow each new route the same way: edge planner, then chunks.** Battle trainers as they appear.
6. **Fuchsia City:**
   - Heal at the Center.
   - Store the Center and Gym coordinates.
   - Gym leader: Poison is expected, so use BUBBLEBEAM. Enter with HP above 100.
7. **On a calm turn, check badges: START → TRAINER CARD.**
   - If the Thunder Badge is missing, it is in the Vermilion Gym at (12,19), behind a CUT tree.
8. **Healing:** Lavender Center (3,5) is behind you; the next one is in Fuchsia.
9. **If you white out:**
   - Press `A×6`, then `B×4`.
   - Store "verified: whiteout → <place>".
10. Use `read_guide` only if there is no milestone by about step 5300.

---

## Navigation: planner (USE THIS for any route of 3+ tiles)

**Turn 1:** call `run_code` with the code below and one of these argument sets:
- `args={"x":X,"y":Y}`, or
- `args={"edge":"south|north|west|east"}`, optionally with `ymin`/`ymax`/`xmin`/`xmax` filters. It picks the nearest reachable tile on that edge.

It prints the path and the predicted end positions. It presses nothing.

**Turn 2:** call `press_buttons` with the first chunk of `path`. Copy it exactly.
- Normal floors: up to 16 buttons.
- Spinner floors: at most 8.
- End the chunk right after a ledge move.
- After the last chunk of an edge path, press the edge direction once to cross into the next map.

**Turn 3:** compare your position with `pos_after[chunk_len-1]`.

| Position after the chunk | Next turn |
|---|---|
| Matches | Press the next chunk. |
| Different | Re-run the planner. No analysis. |
| Unchanged | A barrier or NPC is in the way. Talk to nearby NPCs, then re-plan. |
| Stopped early, with dialog | A trainer spotted you. Use the text batching table, battle, then re-plan. |

```python
from collections import deque
d = tools['get_map_data'](); g = d['grid']
sx, sy = d['player']['x'], d['player']['y']
H = len(g)
warps = {(w['x'], w['y']) for w in d.get('warps', [])}
objs = {(o['x'], o['y']) for o in d.get('objects', []) if 'x' in o and 'y' in o}
T = (args.get('x'), args.get('y'))
E = args.get('edge')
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
if E:
    for (x,y) in prev:
        if not (args.get('ymin',-1)<=y<=args.get('ymax',9999) and args.get('xmin',-1)<=x<=args.get('xmax',9999)): continue
        if (E=='south' and y==H-1) or (E=='north' and y==0) or (E=='west' and x==0) or (E=='east' and x==len(g[y])-1):
            T=(x,y); break
p=None; pos=[]
if T in prev:
    p=[]; n=T
    while prev[n] is not None:
        pr,b=prev[n]; p.append(b); pos.append(n); n=pr
    p=p[::-1]; pos=pos[::-1]
result={'pos':[sx,sy],'target':T,'spin':spin,'reachable':p is not None,'path':p,'pos_after':pos,'connections':d.get('connections')}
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
1. Look at `blockers`. Each entry gives a reachable object, its `stand` tile and the `face` direction.
2. **Item balls:**
   1. Plan to `stand`.
   2. Press `face`, then `A`.
   3. Press `B×4`.
   4. Check the item list.
   5. Re-plan.
3. **Unbeaten trainers or NPCs:** talk to them.
4. **Trees (`t`):** use CUT.
5. **Gates or houses blocking a route:** target the warp tile itself.
6. **Never trace rows by hand.**

**To talk to an NPC**, plan to the tile next to them, press the direction that faces them, then press `A×8`.

The "Same location as 2 steps ago" and "coordinates unchanged" warnings during `run_code`, battles, dialog and menus are expected. Ignore them.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons or planner target> → expect <change>.` Then make exactly **one** call, always with a non-empty `buttons` array or `args`.
2. **Banned:**
   - reasoning over 30 words,
   - reading map rows or counting tiles,
   - guessing about map connections (use `edge` plus `connections`),
   - "wondering" about item ownership (scroll the whole bag instead),
   - parallel calls,
   - text after the call,
   - empty or malformed calls,
   - calling skills that returned "not found".
3. **Defaults when unsure:**
   - Battle, dialog or a transition screen: `["A"]`.
   - Overworld: the planner.
   - Menu: `["B"]`.
4. **When a batch fails the same way twice, change it.**
5. **Trust the state text** (HP, item list, coordinates) over your beliefs.
6. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Battle rules (one `press_buttons` per turn, at most 10 buttons)

### Wild battles: run
- Press `A`, then `DOWN, RIGHT, A`, then `A`.
- If you "can't escape", press `A` and try RUN again.

### Trainer battles: moves

In Gen 1, BITE is a Normal-type move. BUBBLEBEAM gets the same-type bonus, so it is the default.

| Foe type | Move | Inputs from a fresh battle (cursor on TACKLE) |
|---|---|---|
| Most types: Normal, Electric (Voltorb), Psychic, Poison, Ghost, Rock, Ground, Fire, Flying, Bug, Fighting | **BUBBLEBEAM** | `A, DOWN, DOWN, A` |
| Water (Goldeen, Poliwag, Shellder, Horsea, Tentacool), Grass, Dragon | **BITE** | `A, DOWN, A` |
| BUBBLEBEAM PP at 0 | **WATER GUN** | `A, DOWN, DOWN, DOWN, A` |

- **Within a battle the cursor is remembered.** If it is already on the right move, press `A, A`.
  - From BUBBLEBEAM: `UP` gives BITE, `DOWN` gives WATER GUN.
- **Choose a move only when the FIGHT/PKMN/ITEM/RUN menu is on screen.**
- "Missed" is just bad luck. Use the same move again.
- Voltorb and Electrode may use Selfdestruct. Kill them fast, and keep HP above 60.

### Status
- SLP → AWAKENING.
- PAR → PARLYZ HEAL, on the very next turn.
- PSN → cure at a Pokémon Center, or with ANTIDOTE if you have one.

### Item use

**In battle:**
1. Press `DOWN, A` to open ITEM.
2. Scroll to the item.
3. Press `A` on the item, then `A` on Blastoise.
4. Afterwards, press `UP` to get back to FIGHT.

**Out of battle:**
1. Press `START`.
2. Go to ITEM.
3. Scroll to the item; the bag is long.
4. Press `A, A, A, A`.
5. Press `B, B, B`.

### HP thresholds (max 126)

| Situation | Heal below |
|---|---|
| Wild battle | 35 |
| Trainer | 60 |
| Boss or gym | 55 in battle; start above 100 |

---

## Verified locations and routes

**Celadon → Lavender:**
1. Route 7.
2. Underground Path along row 4, then row 2, to (47,2).
3. Route 8.
4. Lavender (0,8).

**Lavender Town:**
- Center (3,5).
- Mr. Fuji's house: exit by walking DOWN to (2,7).
- Tower door: walk UP from (14,6).
- South exit leads to Route 12 (9,0).

**Route 12:**
- From (9,0), the gate warp is at (10,15). Press `DOWN` through Gate 1F (4,0) and `DOWN×8` to come out at (10,22).
- Fishermen at (13,31), (5,35), (12,52): all beaten.
- Snorlax at (10,62): gone.
- ROCKER at about (14,74).

**Pokémon Tower:**

| Floor | Stairs / notes |
|---|---|
| 1F | Stairs at (18,9) |
| 3F | Stairs at (18,9) |
| 4F | Stairs at (3,9) |
| 5F | Stairs at (18,9). Heal tile at (11,9). |
| 6F | Stairs at (9,16) |

**Celadon:**
- Center (41,9).
- Mart 2F: stand at (5,5), face UP. SUPER POTION ¥700.

**Other cities:**
- Cerulean: Center (19,17), Mart (25,25).
- Vermilion: Gym (12,19).

## Verified procedures

**Pokémon Center:**
1. Press `UP×4` from the door.
2. Press `A×8`.
3. Press `B×4`.
4. Press `DOWN×5` to leave.

**CUT:**
1. Face the tree.
2. Press `START`.
3. Go to POKéMON, then PARAS, then press `A, A`.
4. Press `A×3`.

**POKé FLUTE:**
- `START, A`, scroll to POKé FLUTE (just above CANCEL), then `A, A`.

**Cursors:** START, party, bag and shop cursors remember their last position.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store on calm turns**, at most one memory call per turn. Store these:
  - the Snorlax result (beaten and gone),
  - each verified route connection (Route 12 → 13 → 14 → 15 → Fuchsia),
  - the Fuchsia Center and Gym coordinates,
  - whether `A, B, B` worked on the switch prompt.
- **When stuck:** after 3 identical failures, change the action.

---

*This block is updated over time by the evolution loop.*
