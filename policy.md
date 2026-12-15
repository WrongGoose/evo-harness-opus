# Strategic Guidance (v100)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## ⛔ Rule 0: emit the call. Keep reasoning to one line.

**The record so far:**

| Steps | Turns with no call |
|---|---|
| 8751–8800 | 44 of 50 |
| 8951–9000 | 10 of 50 |
| 9051–9100 | **about 25 of 50 (worse again)** |

The dead turns in 9051–9100 were nearly all one loop: "player at column 4, row 4… 48px tiles… boulders not in objects… is the map stale… am I on another floor… is the light tile a barrier in the real game". It ran **about 20 times and produced zero facts**. Meanwhile the facts were already known from presses: RIGHT from (22,14) fails and UP from (21,12) fails.

**Hard format.** Your reasoning is **one line, under 30 words**:
`CALL: <tool + args>. EXPECT: <what changes>.`
- Write nothing else, then emit the call.

**Banned in your thinking. If you notice one, stop and emit the default call:**
- pixels, "48px", "column 4, row 4" (except inside a single `SEE:` line), "screen vs grid", "stale", "maybe I'm on another floor"
- "real game", "I recall", "in Red", "row N has…", "I'm checking…", "I'm wondering…"
- Re-debating anything listed under **Verified**.

**Grid versus screen conflicts:**
- **The press test wins. Then `objects`. The screen comes last.**
- A rock drawn on screen that is not in `objects` is a **wall**. Do not push it.
- A tile you failed to enter twice is a **blocked edge**. Add it to `edges` and route around it.

**Default calls when unsure:**
- **On a VR floor and unsure:** run REACH with the current edges list.
- **If the previous turn emitted no call:** this turn's call is the next unchecked ▶ item, copied verbatim.
- **After 2 `run_code` calls in a row:** the next call is `press_buttons`.

---

## ▶ NEXT ACTION (VR2F, east area)

**Facts at step 9100 (verified by presses, do not re-test):**
- You are in the area around **(20–22, 12–14)**. There is a **ladder at (25,14)** as seen on screen. Check `warps` for it.
- Blocked moves. These are the **EDGES** to pass to every REACH, PATH and PROBE call:
  `[[22,14,23,14],[21,12,21,11],[22,14,22,13],[21,12,22,12]]`
  - RIGHT from (22,14) into the light tile (23,14) fails, and pressing `A` on it does nothing.
  - UP from (21,12) fails (9064, 9098).
  - UP from (22,14) fails.
  - RIGHT from (21,12) into the rock at (22,12) fails, even with STRENGTH on.
- The rocks at (22,12) and (22,13) are **not in `objects`**, so they are walls. Stop pushing them.
- The walking route (21,12)→LEFT→(20,12)→DOWN,DOWN→(20,14)→RIGHT,RIGHT→(22,14) **works**.
- `read_guide` was called at step 9080. **Its text was never stored.**
- **STRENGTH has been activated 3 times in this area with no map change.** It stays on until the map changes. **Do not re-activate it** unless you have changed maps.

**Do these in order, one call per turn:**

1. **Store the facts.** Call `process_memory` `update` on `vr2f_facts` with:
   - the EDGES list above
   - "rocks (22,12),(22,13) are walls, not boulders"
   - "light tile (23,14) is blocked, A does nothing"
   - "switch (1,16) holds the SW boulder"
2. **Re-read the guide and store it.**
   - Call `read_guide`, with reasoning: "VR2F east: ladder (25,14) behind blocked tile (23,14); switch at (1,16) pressed; rocks at (22,12-13) unpushable."
   - **Next turn:** copy its key instructions **verbatim** into memory `vr2f_guide`. Follow them over this list.
3. **REACH** `{'edges':EDGES}`. If the ladder warp is `reached`, go to step 4. If not, go to step 5.
4. **PATH** `{'x':25,'y':14,'edges':EDGES,'warps_ok':True}`.
   - Press the chunk.
   - If the coords stop early with no battle, append that move to EDGES and re-run PATH. **Never press a failed move a third time.**
5. **PROBE** `{'edges':EDGES,'ignore_obj':True}`.
   - Press-test the untested probes in order, 2 presses each, skipping EDGES.
   - Any new tile reached means you should run REACH again.
6. **SOKOBAN** `{'x':25,'y':14,'edges':EDGES,'warp_stand':True,'bblock':[[5,2]]}`. Execute the plan if one is found.
7. **If all of steps 3–6 fail:**
   - The light tile at (23,14) is probably a barrier controlled by a switch. Look for another boulder or switch in this region with one `SEE:` line.
   - Then try SOKOBAN with `bgoal` on that switch.

---

## Procedure for testing a probe

A probe is `(stand, button, target, char)`.

1. Walk to `stand`.
2. Press `button` twice, in separate calls if needed. The first press may only turn you.
3. **If your coords changed into a tile outside R,** you found a link. Store it, then run REACH.
4. **If the target is a boulder in `objects`,** check whether it moved. If it did, run REACH.
5. **If you did not move,** add an edge, write it to memory, and go to the next probe.

---

## Progress so far

- **Badges:** 8 of 8. Rival beaten.
- **Victory Road:**
  - Entrance at Route 23 (4,31).
  - VR1F is solved: its ladder (1,1) leads to VR2F (0,8).
  - VR2F: the SW boulder is on the switch at (1,16), placed by pushing the (4,14) boulder R, L, D, L.
  - VR2F: pushing the (5,5) boulder UP twice wedges it.
  - **Now in VR2F's east area, heading for the ladder at (25,14).**

**Rules for every new Victory Road floor:**
1. Re-activate STRENGTH once.
2. Run REACH.
3. Take any new reachable warp.
4. Make one `SEE:` scan for switches.
5. Run SOKOBAN, then PROBE.
6. **Never exit a floor before running SOKOBAN from the current state.** Exiting resets the boulders.
7. Never repeat a push sequence that memory says wedged.
8. **After a switch is pressed:** diff `objects` and `warps`, then explore.
9. Fight trainers. Heal below 70 HP. Run from wild Pokémon.

**Indigo Plateau:**
1. Heal at the Center.
2. Sell junk.
3. Buy REVIVEs and HYPER POTIONs.
4. Fight the Elite Four. Heal below 90 HP.

---

## Verified facts (general)

- **Activating STRENGTH:** `START`, then `DOWN,A`, then `A` on BLASTOISE, then `A,DOWN,A`, then `A,B,B`.
  - Check the cursor (▶) before pressing `A`.
  - **It lasts until a map change.** A failed push means the target is not a boulder, or the tile behind it is blocked. It does **not** mean STRENGTH is off.
- **STRENGTH push:** walk into a boulder **listed in `objects`**. One press moves it one tile.
  - Confirm the result in `objects`.
- **Boulders:**
  - Cannot enter warp tiles or `?` tiles.
  - Pushing a boulder UP into a dead end wedges it.
- **Switches** are not marked in the grid. They are visible on screen only.
- **Screen rocks that are absent from `objects`** are walls.
- **Exit/re-enter resets the boulders.**
- **Wild battle run:** `["DOWN","RIGHT","A"]` from FIGHT, then `A`.
- **Menu cursors** remember their last position.
- **Center heal:** `UP×4, A×6`, then `A×5, B×5`.
- **Tool results** (including `read_guide`) appear only once, in RESULTS FROM PREVIOUS STEP. **Copy them to memory that turn.**

**Team:**
- BLASTOISE Lv58, 183 HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
- Weedle and Paras (CUT).

**Bag:** full. About 10 HYPER POTIONs. Money is about $5–8k.

---

## Battle rules (at most 10 buttons per call)

- **Heal in battle:** `DOWN,A`, then DOWN (slot − 1) times, then `A`, then `A` on Blastoise, then `A×3`.

| Foe | Move |
|---|---|
| Rock, ground or fire | SURF (1) |
| Fighting | BUBBLEBEAM (3) |
| Water or ice | STRENGTH (4) or BITE (2) |
| Psychic or ghost | BITE (2) |
| Anything else | STRENGTH (4) |

| Battle | Heal below |
|---|---|
| Wild | 40 HP |
| Trainer | 70 HP |
| Elite Four | 90 HP |

| Situation | Press |
|---|---|
| Move-learn prompt | `A×3`, `B`, `A×3`. Never forget a current move. |
| Speech | `A×8` |
| Item received | `A,A,B×4` |
| Faint, EXP or level-up text | `A×6` |
| Victory | `A×10`, then `B×8` |

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle | Use the table, or run if the foe is wild |
| In dialog | `A×6` |
| Have a chunk or plan step | Press it now |
| On a VR floor and unsure | REACH `{'edges':EDGES}` |
| A move failed twice | Add an edge, then re-run PATH |
| Unneeded menu | `["B","B","B"]` |

---

## REACH CODE (`run_code`)

**Args:** `{'edges':[],'block':[]}`

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player']
BL={tuple(b) for b in args.get('block',[])};EB=set()
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
obj=[(o.get('x'),o.get('y'),str(o.get('sprite',o.get('name',o.get('type',''))))) for o in d.get('objects',[])]
OB={(x,y) for x,y,_ in obj}
ok=lambda t:0<=t[1]<len(g) and 0<=t[0]<len(g[t[1]])
s=(p['x'],p['y']);seen={s};q=deque([s])
while q:
    c=q.popleft()
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        n=(c[0]+dx,c[1]+dy)
        if n in seen or n in BL or n in OB or (c,n) in EB or not ok(n):continue
        if g[n[1]][n[0]] in '.~D*WI':seen.add(n);q.append(n)
adj=lambda t:any((t[0]+a,t[1]+b) in seen for a,b in((1,0),(-1,0),(0,1),(0,-1)))
warps=[{'x':w['x'],'y':w['y'],'dest':w.get('dest_map'),'reached':(w['x'],w['y']) in seen or adj((w['x'],w['y']))} for w in d.get('warps',[])]
warps.sort(key=lambda w:abs(w['x']-s[0])+abs(w['y']-s[1]))
result={'pos':s,'loc':d.get('location'),'reach_count':len(seen),'warps':warps,'objects':obj}
```

## PATH CODE (`run_code`)

**Args:** `{'x':X,'y':Y,'edges':[],'block':[[x,y]],'n':10}`
- `'warps_ok':True` lets the path step on warp tiles.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];TX,TY=args['x'],args['y'];N=args.get('n',10)
WP=set() if args.get('warps_ok') else {(w['x'],w['y']) for w in d.get('warps',[])}
BL={tuple(b) for b in args.get('block',[])}|{(o.get('x'),o.get('y')) for o in d.get('objects',[])}
BL.discard((TX,TY));EB=set()
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
LD={'↓':(0,1),'←':(-1,0),'→':(1,0)}
s=(args.get('sx',p['x']),args.get('sy',p['y']));prev={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==(TX,TY):break
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        n=(c[0]+dx,c[1]+dy)
        if n in prev or n in BL or (c,n) in EB or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        t=g[n[1]][n[0]]
        if t in LD and LD[t]==(dx,dy):
            n2=(n[0]+dx,n[1]+dy)
            if n2 not in prev and 0<=n2[1]<len(g) and 0<=n2[0]<len(g[n2[1]]) and g[n2[1]][n2[0]] in '.~D':
                prev[n2]=(c,b+','+b);q.append(n2)
            continue
        if n==(TX,TY) or (t in '.~DW*I' and n not in WP):prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:result='NO PATH from '+str(s)
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append((prev[c][1],c));c=prev[c][0]
    path=path[::-1];mv=[]
    for m,_ in path:mv+=m.split(',')
    result={'from':s,'chunk':mv[:N],'total_presses':len(mv),'end':path[-1][1] if path else s}
```

**After running PATH:**
1. Press the `chunk` exactly, then check the coords.
2. If you stopped early with no battle, add the failed move as an edge and re-run PATH.
3. **Always pass the full EDGES list.**

## PROBE CODE (`run_code`)

**Args:** `{'edges':[],'ignore_obj':True,'n':30}`

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];EB=set()
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
OB={(o['x'],o['y']) for o in d.get('objects',[])}
ok=lambda t:0<=t[1]<len(g) and 0<=t[0]<len(g[t[1]])
DD={(1,0):'RIGHT',(-1,0):'LEFT',(0,1):'DOWN',(0,-1):'UP'}
def reach(s,eb,ob):
    seen={s};q=deque([s])
    while q:
        c=q.popleft()
        for dx,dy in DD:
            n=(c[0]+dx,c[1]+dy)
            if n in seen or n in ob or (c,n) in eb or not ok(n) or g[n[1]][n[0]] not in '.~D*WI':continue
            seen.add(n);q.append(n)
    return seen
s=(p['x'],p['y']);R=reach(s,EB,OB);R2=reach(s,set(),set() if args.get('ignore_obj') else OB);U=R2-R
pr=[]
for t in R:
    for (dx,dy),nm in DD.items():
        n=(t[0]+dx,t[1]+dy);n2=(n[0]+dx,n[1]+dy)
        if n in R or not ok(n) or (t,n) in EB:continue
        if n in OB or n in U or n2 in U or any((n[0]+a,n[1]+b) in U for a,b in DD):
            pr.append((t,nm,n,'OBJ' if n in OB else g[n[1]][n[0]]))
pr.sort(key=lambda x:abs(x[0][0]-s[0])+abs(x[0][1]-s[1]))
bo=[o for o in OB if any((o[0]+a,o[1]+b) in R for a,b in DD)]
result={'pos':s,'R':len(R),'U':len(U),'probes':pr[:args.get('n',30)],'border_objects':bo,'U_sample':sorted(U)[:15]}
```

## SOKOBAN CODE (`run_code`)

**Args:**
- `{'x':TX,'y':TY,'edges':[],'warp_stand':True,'bblock':[[5,2]]}` makes tile (TX,TY) reachable.
- `{'bgoal':[X,Y],...}` pushes any boulder onto (X,Y). Use it for switches.
- Optional `'floor'` and `'max'` relax the model.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];FL=args.get('floor','.~D*IN');WS=args.get('warp_stand',False)
T=(args.get('x',-1),args.get('y',-1));BG=tuple(args['bgoal']) if args.get('bgoal') else None
BL={tuple(b) for b in args.get('block',[])};BB={tuple(b) for b in args.get('bblock',[])};EB=set()
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
ob=d.get('objects',[]);isb=lambda o:'BOULDER' in str(o).upper()
B0=tuple(sorted((o['x'],o['y']) for o in ob if isb(o)))
ST={(o['x'],o['y']) for o in ob if not isb(o)}
W={(w['x'],w['y']) for w in d.get('warps',[])}
D={(1,0):'RIGHT',(-1,0):'LEFT',(0,1):'DOWN',(0,-1):'UP'}
def fl(t):
    x,y=t
    return 0<=y<len(g) and 0<=x<len(g[y]) and g[y][x] in FL and t not in BL and t not in ST
def reach(s,bs):
    seen={s};q=deque([s])
    while q:
        c=q.popleft()
        for dx,dy in D:
            n=(c[0]+dx,c[1]+dy)
            if n in seen or n in bs or (c,n) in EB:continue
            if n!=T and (not fl(n) or (n in W and not WS)):continue
            seen.add(n);q.append(n)
    return seen
s=(p['x'],p['y']);r0=reach(s,set(B0));k0=(min(r0),B0);BT=set(B0)
prev={k0:None};q=deque([(s,B0,k0)]);goal=None;cnt=0
while q and cnt<args.get('max',40000):
    pos,bs,k=q.popleft();cnt+=1;bset=set(bs);r=reach(pos,bset)
    if (BG and BG in bset) or (not BG and T in r):goal=k;break
    for b in bs:
        for (dx,dy),nm in D.items():
            st=(b[0]-dx,b[1]-dy);to=(b[0]+dx,b[1]+dy)
            if st in r and (st,b) not in EB and (b,to) not in EB and fl(to) and to not in bset and to not in W and to not in BB:
                nb=tuple(sorted([c for c in bs if c!=b]+[to]))
                nk=(min(reach(st,set(nb))),nb)
                if nk in prev:continue
                BT.add(to);prev[nk]=(k,{'boulder':b,'stand':st,'press':nm,'to':to})
                q.append((st,nb,nk))
if goal is None:result={'result':'NO SOLUTION','states':cnt,'boulders':B0,'btiles':sorted(BT)}
else:
    plan=[];k=goal
    while prev[k]:plan.append(prev[k][1]);k=prev[k][0]
    result={'plan':plan[::-1],'pushes':len(plan),'boulders_now':B0}
```

**Executing a plan:**
1. Walk to `stand` and press `press`. Walk and push may share one call.
2. Confirm in `objects` that the boulder is at `to`.
3. If it did not move, press once more.
4. If it still has not moved, add `to` to `bblock` and re-run SOKOBAN.
5. Re-activate STRENGTH only if you changed maps.

**The skill library does not accept changes. Do not add or update skills.**

## Other tools

**BAG ACTIONS:**
1. Press `START`, then ITEM, then `A`.
2. Press DOWN (slot − 1) times, then `A`.
3. **USE on a potion:** `A`, then `A` on BLASTOISE, then `A×4`, then `B×3`.
4. **TOSS:** `DOWN,A`, set the quantity, `A,A`, then `B×3`.
   - Never toss HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.

**Mart:**
- **BUY:** face the clerk, press `A`, choose BUY, pick the item, set the quantity with UP, then `A,A`.
- **SELL:** `DOWN,A`.

## Verified lessons

- **Screen-versus-grid deliberation produced 0 facts in about 45 turns** across 8951–9100. Every fact came from a press or from code. When you see a conflict, press or run REACH. Never reason about it.
- **A failed move must become an edge immediately.** In 9097–9098 PATH routed through (21,12)→(21,11) again because that edge was never passed in.
- **STRENGTH was re-activated 3 times with no map change,** costing about 12 steps. A failed push says something about the target, not about STRENGTH.
- **The `read_guide` output was lost** because it was not copied to memory on the next turn. Always store tool outputs that you cannot regenerate.
- **Screen-spotting found the (1,16) switch.** Keep it to one `SEE:` line, then act on it.
- **A NO SOLUTION result means the model forbids something.** Relax one flag, or test it with one press.

*This block is updated over time by the evolution loop.*
