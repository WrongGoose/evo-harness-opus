# Strategic Guidance (v53)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **never verified**.
  - Rainbow: Erika beaten at ~3750.
- **Story done:**
  - Giovanni at the Rocket Hideout.
  - Pokémon Tower.
  - POKé FLUTE received.
  - Route 12 Snorlax woken, beaten and gone.
- **Team:**
  - **BLASTOISE Lv41+**, max HP **135**.
  - Moves, in slot order: **1 SKULL BASH** (new, replaced TACKLE), 2 BITE, 3 BUBBLEBEAM, 4 WATER GUN.
  - Paras knows CUT.
- **Key items (verified):** S.S. TICKET, HM01, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs.
- **Step 4600:**
  - **Route 13** at (27,10), heading **west**, HP 70/135.
  - In a JR.TRAINER battle (Poliwag fainted, more may follow).
  - Trainers beaten on Route 13: (51,10) area and (48,11) (6 Pokémon).
- **Verified route so far:** Route 12 south → **Route 13** (you walked into it; store this in memory).
- **Current milestone:** reach **Fuchsia City** and win the 5th badge.
  - Expected route (a hypothesis): Route 13 west → Route 14 (south) → Route 15 (west) → Fuchsia.

---

## Lessons from steps 4551–4600

1. **Battling is working.** Every trainer went down in one hit per Pokémon. Keep doing that.
2. **Each new trainer Pokémon cost 3 turns** (`A` / `A` / `DOWN, A`) for the "about to use X / change POKéMON?" sequence. Compress it (see the batching table): from the "about to use" text, press `A, A, DOWN, A` in one turn.
   - If the party screen opens instead, press `B` once. Then store which one worked in memory.
3. **Malformed turns came back** (4575, 4577, 4578: `ResponseAdapter`, no call). They happened mid-battle on simple screens.
   - When the screen is plain text, the answer is always `press_buttons ["A"]`.
   - Keep reasoning to one short line.
4. **Step 4591 drifted into reading map rows.** Don't. Just call the planner with `{"edge":"west"}`.
5. **The victory sequence takes 2 turns** (`A×10`, then the prize text needs `A×5`). That is fine.
6. **No memory was written in 50 steps.** On the next calm overworld turn, store "verified: Route12 south edge → Route13".

---

## Text batching (one turn each)

| Screen shows | Press |
|---|---|
| Trainer pre-battle speech | `A×6` |
| "X wants to fight" / "Go! BLASTOISE!" | `A, A, A` (stop at the menu) |
| FIGHT menu, cursor already on the wanted move | `A, A` |
| "Foe X fainted!" / EXP text in a trainer battle | `A×3`, then read the screen |
| **"Trainer is about to use X!"** | **`A, A, DOWN, A`** (selects NO). If the party screen appears, press `B`. |
| Switch prompt already showing YES/NO | `DOWN, A` |
| "Foe X fainted!" in a wild battle | `A×6` |
| "RED defeated …" / prize / post-battle speech | `A×10`, then `A×5` if text remains |
| NPC or story speech | `A×8`, then `B×4` if an item was received |
| Level-up stats box | `A×3` |

**Move-learn prompt:**
- Never forget BUBBLEBEAM or BITE.
- SKULL BASH (slot 1) or WATER GUN may be forgotten.

---

## Plan from here

1. **Finish the current JR.TRAINER battle** using the table.
2. **On the first calm overworld turn:**
   - Store the Route 12→13 connection in memory (one call).
   - If HP is below 70, use a SUPER POTION (START → ITEM, scroll down).
3. **Continue west on Route 13.**
   - Run the planner with `{"edge":"west"}`.
   - If that is unreachable, try `{"edge":"south"}`.
   - Read `result['connections']`; it lists the real neighbours. Do not reason over rows.
4. **When the planner reaches an edge tile, press that direction once.**
   - Expect the location name to change.
   - Store "verified: <map> → <map> via <edge>".
5. **Routes 14 and 15:** same method (edge planner, then chunks). Battle trainers as they appear.
6. **Fuchsia City:**
   - Heal at the Center.
   - Store the Center and Gym coordinates.
   - Gym leader: Poison is expected, so use BUBBLEBEAM. Enter with HP above 110.
7. **On a calm turn in Fuchsia, check badges: START → TRAINER CARD.**
   - If the Thunder Badge is missing, it is in the Vermilion Gym at (12,19), behind a CUT tree.
8. **If you white out:**
   - Press `A×6`, then `B×4`.
   - Store "verified: whiteout → <place>".
9. Use `read_guide` only if there is no milestone by about step 5300.

---

## Navigation: planner (USE THIS for any route of 3+ tiles)

**Turn 1:** call `run_code` with the code below and one of these argument sets:
- `args={"x":X,"y":Y}`, or
- `args={"edge":"south|north|west|east"}`, optionally with `ymin`/`ymax`/`xmin`/`xmax` filters.

It prints the path and the predicted end positions. It presses nothing.

**Turn 2:** call `press_buttons` with the first chunk of `path`. Copy it exactly.
- Normal floors: up to 16 buttons.
- Spinner floors: at most 8.
- End the chunk right after a ledge move.
- After the last chunk of an edge path, press the edge direction once.

**Turn 3:** compare your position with `pos_after[chunk_len-1]`.

| Position after the chunk | Next turn |
|---|---|
| Matches | Press the next chunk. |
| Different | Re-run the planner. No analysis. |
| Unchanged | A barrier or NPC is in the way. Talk to it, then re-plan. |
| Stopped early, with dialog | A trainer spotted you. Battle, then **re-run the planner**. The old path is stale. |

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
6. **If the west edge is unreachable, try the other edges** (south first) before anything else.
7. **Never trace rows by hand.**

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
   - Battle, dialog or a transition screen: `press_buttons ["A"]`.
   - Overworld: the planner.
   - Menu: `["B"]`.
4. **When a batch fails the same way twice, change it.**
5. **Trust the state text** (HP, item list, coordinates, move names) over your beliefs.
6. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Battle rules (one `press_buttons` per turn, at most 10 buttons)

### Wild battles: run
- Press `A`, then `DOWN, RIGHT, A`, then `A`.
- If you "can't escape", press `A` and try RUN again.

### Trainer battles: moves

In a fresh battle the cursor is on slot 1 (SKULL BASH). In Gen 1, BITE is a Normal-type move.

| Foe | Move | Inputs from a fresh battle |
|---|---|---|
| Weak route Pokémon (Pidgey, Rattata, Meowth, Pikachu, etc.) | **WATER GUN** one-shots them and saves BUBBLEBEAM PP | `A, DOWN, DOWN, DOWN, A` |
| Strong or gym Pokémon; Rock, Ground, Fire, Poison | **BUBBLEBEAM** | `A, DOWN, DOWN, A` |
| Water (Poliwag, Goldeen, Tentacool, …), Grass, Dragon | **BITE** (verified: crit one-shot on Poliwag) | `A, DOWN, A` |

- **Within a battle the move cursor is remembered.** If it is already on the right move, press `A, A`.
  - From BUBBLEBEAM: `UP` gives BITE, `DOWN` gives WATER GUN.
- Avoid SKULL BASH: it takes 2 turns.
- **Choose a move only when the FIGHT/PKMN/ITEM/RUN menu is on screen.**
- "Missed" is just bad luck. Use the same move again.
- Voltorb and Electrode may use Selfdestruct. Kill them fast, and keep HP above 65.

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
3. Scroll to the item; the bag is long, and key items are near CANCEL.
4. Press `A, A, A, A`.
5. Press `B, B, B`.

### HP thresholds (max 135)

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer, mid-battle | 60 |
| Out of battle, before walking on | 70 |
| Boss or gym | 60 in battle; start above 110 |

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
- Snorlax at (10,62): gone.
- Trainers: all beaten.
- The southern part leads to Route 13.

**Route 13:**
- Arrived from Route 12; the route runs west.
- Trainers beaten near (51,10), (48,11) and (27,10).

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

**Cursors:** START, party, bag, shop and in-battle move cursors remember their last position.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store on calm overworld turns**, at most one memory call per turn. Store these:
  - the Route 12→13 connection, and each later connection (13 → 14 → 15 → Fuchsia),
  - Blastoise's moves now (SKULL BASH in slot 1),
  - the result of `A, A, DOWN, A` on the "about to use" prompt,
  - the Fuchsia Center and Gym coordinates.
- **When stuck:** after 3 identical failures, change the action.

---

*This block is updated over time by the evolution loop.*
