# Strategic Guidance (v75)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (6):** Boulder, Cascade, Thunder, Rainbow, Soul, Marsh.
  - Still missing: **Volcano (Cinnabar)** and **Earth (Viridian)**.
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone.
  - SURF, STRENGTH, CARD KEY.
  - Silph Co. (MASTER BALL), Saffron Gym.
  - Surfed Route 21 to Cinnabar.
- **Now (step 6800):**
  - You are in **PokemonMansion1f at (25,3)**, in the overworld, with HP 161.
  - You are walking a PATH CODE route to the B1F warp area at (21,23).
  - The planned route is (26,10) → gate (24,13) → (22,14) → gate (20,17)/(21,17) → (21,23).
  - The switch at (2,5) was toggled again at steps 6780–6783, possibly more than once. **The current state of every gate is unknown.** Test each gate by walking into it.
- **Team:**
  - BLASTOISE, about Lv50. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4). Keep these moves.
  - Paras knows CUT.
- **Key items:** CARD KEY, S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, HELIX FOSSIL, TOWN MAP, RARE CANDY, MASTER BALL, TMs.

---

## Immediate plan (one call per turn)

1. **Continue toward (21,23).**
   - Rerun PATH CODE with `args={'x':21,'y':23,'block':[[14,3],[15,3],[16,7],[17,7]]}`. Add any gate you have just seen closed.
   - Press its `chunk` (the first 8 moves).
   - Leave out of `block` any gate you need to pass whose state is unknown. Walking into it is the test: if you pass, it is open; if your position doesn't change, it is closed.
2. **If (24,13) and (20,17)/(21,17) are both open:** reach (21,23), then run WARP LIST and take the B1F warp.
3. **If either gate is closed,** do **not** walk back and forth to the switch again without a reason.
   - Lesson from the last window: with one switch state, (24,13) was open but (20,17)/(21,17) was closed. These two gates are probably in **opposite sets**, so one switch state cannot open both.
   - In order, try:
     - **a.** Run PATH CODE to (21,23) with the closed gates in `block`. If it returns a path (for example a route around the gates through the building's exits/doors), follow it.
     - **b.** If it returns NO PATH, the target needs the other switch state plus a different entry. Run WARP LIST and explore the stairs up to **2F/3F**. Those floors likely hold more switches and a way down to the other side (hypothesis).
     - **c.** Only toggle (2,5) again with a written prediction of which gates will change. Then verify each gate by walking into it.
4. **On every Mansion floor:**
   - Run WARP LIST first.
   - Treat every statue as a switch: stand **below** it, face UP, and press A.
   - Pick up every `O` item, and check that the bag list changes.
   - Goal: the Gym key (hypothesis: SECRET KEY).
5. **Heal, then take the Cinnabar Gym.**
   - Heal at the Cinnabar Center.
   - Use SURF (1) on fire types.
   - Start the leader fight above 125 HP.
6. **Return to Viridian.**
   - Surf north via Route 21 to Pallet, then take Route 1 north.
   - Test whether the Viridian Gym opens.

**WARP LIST (`run_code`):**
```python
d=tools['get_map_data']()
result=[(i+1,w['x'],w['y'],w.get('dest_map')) for i,w in enumerate(d.get('warps',[]))]
```

---

## Empty-turn rule (still the #1 risk)

**What went wrong (steps 6751–6800):**
- At least 5 turns had no useful call: 6759, 6765, 6767, 6772 and 6796.
- The causes:
  - **Converting screenshot pixels to world tiles in prose** (6759, 6765, 6767).
  - **Re-deriving which moves were left in an old path list** (6772, 6796).
  - Tracing grid rows to plan routes in prose (6768).

**Hard rules:**
1. **Reasoning has at most 2 sentences and no more than 2 coordinate pairs.**
   - Never trace map rows, never recall source code, and never re-count old path lists.
   - **If you lost track of the path, rerun PATH CODE.** It costs one turn; deliberating costs more.
2. **Screen-to-world conversion is a fixed formula. Do not re-derive it.**
   - The player is always drawn at screen tile (col 4, row 4). Each tile is 48 px in the screenshot.
   - A sprite at screen tile (c,r) is at world **(px+c-4, py+r-4)**.
   - Apply the formula in one sentence, add the tile to `block`, and run PATH CODE.
3. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make the call and write nothing after it.
4. **If the previous step was empty, this turn is one call from the defaults table, with at most 15 words of reasoning.**
5. **When the context is `dialogue` or `battle`, or a menu is on screen, the call is `press_buttons`.**
6. **If you are unsure what a sprite is,** add its tile to `block` and route around it.

## Defaults when unsure

| Situation | Default action |
|---|---|
| Dialogue, **not** in front of a switch or statue | `["A","A","A"]` |
| Dialogue in front of a switch ("Who wouldn't?" or after YES) | `["A","DOWN"]` (close it, step away) |
| Repeat or locked text | `["B","B"]` |
| Wild battle, "appeared" text | `["A"]` |
| Wild battle menu, cursor on FIGHT | `["DOWN","RIGHT","A"]` |
| "Got away safely" | `["A","A"]` |
| Trainer or battle text | `["A","A","A"]` |
| "Will you change Pokémon?" or "about to use" | `["B"]` |
| Menu or bag you don't need | `["B","B","B"]` |
| Overworld, target known | PATH CODE, then press its `chunk` |
| Overworld, target unknown | WARP LIST |
| Lost track of the path / interrupted by a battle | Rerun PATH CODE |
| Map shows walkable but you are blocked | Add the tile to `block`, then rerun PATH CODE |
| PATH CODE returns NO PATH | GATE+WARP SCAN, or WARP LIST → other floors |
| `nav_to` in the Mansion | Don't. It gives `'grid'` errors there. |
| No path and the map has pads | PAD GRAPH |
| At a map edge and the map didn't change | Shift one tile sideways, then press the edge direction ×2 |

---

## Verified lessons

**Wild battle escape (verified again at 6751–6794):**
- **The one-call run `["B","B","DOWN","RIGHT","A","B","B","B"]` FAILED twice** (6751 and 6776). The menu was still on FIGHT afterward. Do not use it.
- Use the 3 calls instead:
  1. `["A"]`
  2. `["DOWN","RIGHT","A"]`
  3. `["A","A"]`
- Then rerun PATH CODE from your new position.

**Pokémon Mansion switches:**
- Pressing A on the statue **from the side did nothing**.
- **From below, facing UP,** A opens "secret switch". Then press A for YES.
- **Pressing A×3 repeatedly while facing the statue re-triggers the switch.** Each extra trigger may toggle the gates again (seen at 6780–6782).
- **Safe sequence (two calls):**
  1. `["A","A"]`, to get to YES and "Who wouldn't?".
  2. `["A","DOWN"]`, to close the dialog and step away (verified at 6783).
- Each toggle flips **sets** of gates. Opening one barrier can close another.
- **Gates seen on 1F:**
  - (14,3)/(15,3)
  - (16,7)/(17,7)
  - (24,13)/(25,13)
  - (20,17)/(21,17)
- One observed state: (24,13) open while (16,7) and (20,17) were closed.
- **The ASCII grid shows gates as walkable `.`**. Truth is whether your position changes, or the screenshot. Pass closed gates in `block`.
- Detour around a closed (14,3): row 4 → row 1 → (11,1) → row 2 → (4,2).

**Start menu cursor:**
- The cursor remembers its last position. Press `START` alone and read the ▶ before pressing `A`.
- If you land in the POKéDEX, `B, DOWN, A` reaches the party screen.

**Ledges:** a long route returns "no path" across ledges. Target a nearer tile past the ledge.

**CUT:**
1. Stand next to the tree and face it.
2. Press `START`, then go to POKéMON → PARAS, then `A×4`.
3. Press `B,B`.

**SURF:**
1. Face the water.
2. Press `START`, then go to POKéMON → BLASTOISE, then `A,A`.
3. Press `A` past "got on".

**Warp ids:** `dest_warp_id` N means warp list entry **N-1**.

**Card Key gates (`G`):** stand next to the gate, face it, press `A`, then `["B","B"]`.

**Trainers:** a `stuck` result may mean a trainer spotted you. Beaten trainers block their tile; treat them as walls.

**PAD GRAPH (`run_code`):** finds the chain of pads to a target tile. Pass `args={'x':X,'y':Y}`.
```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];W=d.get('warps',[]);T=(args['x'],args['y'])
def region(s):
    seen={s};q=deque([s])
    while q:
        c=q.popleft()
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            n=(c[0]+dx,c[1]+dy)
            if n in seen or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
            if g[n[1]][n[0]] in '.~DI' or any((w['x'],w['y'])==n for w in W):seen.add(n);q.append(n)
    return seen
s=(p['x'],p['y']);prev={s:None};q=deque([s]);hit=None
while q:
    c=q.popleft();R=region(c)
    if T in R:hit=c;break
    for w in W:
        if (w['x'],w['y']) in R and w.get('dest_warp_id') and str(w.get('dest_map','')).upper().replace('_','') in d['location'].upper().replace('_',''):
            i=int(w['dest_warp_id'])-1
            if 0<=i<len(W):
                n=(W[i]['x'],W[i]['y'])
                if n not in prev:prev[n]=(c,(w['x'],w['y']));q.append(n)
if not hit:result='NO PAD ROUTE'
else:
    pads=[];c=hit
    while prev[c]:pads.append(prev[c][1]);c=prev[c][0]
    result={'pads_in_order':pads[::-1],'then_target':T}
```

**GATE+WARP SCAN (`run_code`):**
```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player']
s=(p['x'],p['y']);seen={s};q=deque([s])
while q:
    c=q.popleft()
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        n=(c[0]+dx,c[1]+dy)
        if n in seen or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        if g[n[1]][n[0]] in '.~D':seen.add(n);q.append(n)
gates=[]
for y,row in enumerate(g):
    for x,ch in enumerate(row):
        if ch=='G':
            for dx,dy,b in((1,0,'LEFT'),(-1,0,'RIGHT'),(0,1,'UP'),(0,-1,'DOWN')):
                a=(x+dx,y+dy)
                if a in seen:gates.append({'gate':(x,y),'stand':a,'face':b})
W=[w for w in d.get('warps',[]) if any((w['x']+dx,w['y']+dy) in seen for dx,dy in((0,0),(1,0),(-1,0),(0,1),(0,-1)))]
result={'reachable_gates':gates,'reachable_warps':W}
```

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run** with the 3-call sequence above.

**Trainer move choice:**

| Foe | Move |
|---|---|
| Normal types and weak birds | BUBBLEBEAM (3) or STRENGTH (4) |
| Fire, rock or ground types (Cinnabar, Mansion) | SURF (1) |
| Water foes | STRENGTH (4) |
| Grass foes | STRENGTH (4), with BITE (2) as the backup |
| Psychic foes, strong foes, leaders | SURF (1) |

**Picking a move:**
- `A×4` reuses the remembered move.
- To change moves, press `A` and read the ▶ cursor. Then, in **one** call, press UP/DOWN to the move and `A×4`.

**Switch prompt after a foe faints:** press `A×6`, then press `["B"]` until the next foe appears.

**Move-learn prompt:** `A×3`, then `B`, then `A×3`. Never forget SURF, BITE, BUBBLEBEAM or STRENGTH.

**Item use:**
- First find the item's index with `run_code`.
- In battle: `DOWN, A`, then the counted DOWNs, then `A×3`.
- Out of battle: `START`, then go to ITEM, then the counted DOWNs, then `A×4`, then `B×3`.

**Heal thresholds:**

| Situation | Heal below |
|---|---|
| Wild battle | 40 HP |
| Trainer | 70 HP |
| Gym leader or boss | Start above 125 HP |

- **Status cures:** PSN → ANTIDOTE, SLP → AWAKENING, PAR → PARLYZ HEAL. Cure paralysis before any boss.
- **If you black out:** note where you woke up, store it, and walk back.

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| Text after "received X" | `B×6` |
| Trainer speech | `A×6` |
| Foe fainted / EXP text | `A×6` |
| Victory / prize / badge text | `A×10`, then `A×6,B×4` |
| Switch prompt ("Press it?") | `["A","A"]`, then `["A","DOWN"]` |

---

## PATH CODE (`run_code`), the main navigation tool

- Pass `args={'x':X,'y':Y,'block':[[x,y],...]}`.
- Optionally add `'warps_ok':True` to allow stepping onto pads.
- It returns the next 8-move `chunk` and the tile where that chunk ends (`chunk_end`).
- Next turn, press exactly `chunk`. Then compare your position with `chunk_end`.
  - If they match, press the next chunk or rerun PATH CODE.
  - If they don't match, you were blocked or interrupted. Add the blocking tile to `block` and rerun PATH CODE.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];TX,TY=args['x'],args['y']
WP=set() if args.get('warps_ok') else {(w['x'],w['y']) for w in d.get('warps',[])}
BL={tuple(b) for b in args.get('block',[])}
s=(p['x'],p['y']);prev={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==(TX,TY):break
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        n=(c[0]+dx,c[1]+dy)
        if n in prev or n in BL or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        if n==(TX,TY) or (g[n[1]][n[0]] in '.~DW' and n not in WP):prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:result='NO PATH'
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append((prev[c][1],c));c=prev[c][0]
    path=path[::-1];ch=path[:8]
    result={'chunk':[m for m,_ in ch],'chunk_end':ch[-1][1],'total':len(path),
            'checkpoints':[path[i][1] for i in range(7,len(path),8)]}
```
- PATH CODE treats `W` as walkable for surfing. On land, check that the path avoids `W`.
- The skill library does not accept changes. Do not add or update skills.

---

## Navigation reference

**Pokémon Center:**
- Call 1: `UP×4, A×8`.
- Call 2: `A×5, B×5`.

| City | Center location |
|---|---|
| Lavender | (3,6) + UP |
| Celadon | (41,9) |
| Cerulean | (19,17) |
| Fuchsia | (19,28) + UP |
| Saffron | (9,29) |
| Viridian, Cinnabar | Find it with WARP LIST, then store it. |

**Known routes (verified):**
- **Pallet → Cinnabar:**
  1. SURF from Pallet (8,15), facing LEFT.
  2. `DOWN×4` → Route 21.
  3. Stay at x=8 and press `DOWN×10` repeatedly.
- **Viridian ↔ Pallet:** Viridian (20,35) → Route 1 → Pallet (10,1).
- **Route 2 → Viridian:**
  1. CUT the tree at (12,68) from (13,68).
  2. Walk from (8,71) DOWN → Viridian (18,1).

## Knowledge management

- Memory writes take one turn each. Do them only in calm overworld moments, never mid-dialog or mid-battle.
- **On the next calm overworld turn,** make one `process_memory` add with these entries:
  1. "verified: Mansion 1F switch at (2,5). Stand at (2,6), face UP, press A,A, then A+DOWN to exit (extra A re-triggers it). Gates: (14,3), (16,7), (24,13), (20,17) (each 2 wide). (24,13) and (20,17) seemed to be in opposite sets. The grid shows gates as walkable."
  2. "verified: the one-call run [B,B,DOWN,RIGHT,A,B,B,B] fails. Use A / DOWN,RIGHT,A / A,A."
  3. "verified: in the Mansion, nav_to gives 'grid' errors. Use PATH CODE. Screen tile (c,r) = world (px+c-4, py+r-4)."
- On each new Mansion floor, store its warps, switches and gate states in one call.

*This block is updated over time by the evolution loop.*
