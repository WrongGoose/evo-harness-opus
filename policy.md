# Strategic Guidance (v101)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## ⛔ Rule 0: emit the call. Keep reasoning to one line.

**The record so far:**

| Steps | Turns with no call |
|---|---|
| 8751–8800 | 44 of 50 |
| 9051–9100 | about 25 of 50 |
| 9151–9200 | **about 14 of 50 (better, still too many)** |

**What the dead turns in 9151–9200 looked like:**
- At 9164–9170, the agent spent 7 turns on "raised platform… cliff edge… row 2 vs row 1… recalling the 3F layout" while standing at (9,3).
- The fix was a single press: `DOWN×4` at 9171–9175. It worked immediately.
- At 9183, 9188–9190 and 9195, the agent wrote layout essays about "enclosed area, rows 7–9", "platform left edge" and "screen coordinates".
- At 9182 and 9189, the agent emitted broken or empty output ("I", "ResponseAdapter object").

**Hard format.** Your reasoning is **one line, under 30 words**:
`CALL: <tool + args>. EXPECT: <what changes>.`
- Write nothing else, then emit the call.

**Banned in your thinking. If you notice one, stop and emit the default call:**
- pixels, "48px", "screen coordinates", "screen vs grid", "stale", "another floor"
- "raised platform", "cliff", "enclosed", "row N has…", "rows N–M look…"
- "real game", "I recall", "recalling", "I'm checking…", "I'm wondering…", "I'm weighing…", "I'm working out…"
- Re-debating anything listed under **Verified**.

**Default calls when unsure:**
- **Stuck on a tile, or PATH failed twice from the same tile:** run the **ESCAPE TEST**. Press each untested direction twice, one direction per call. Record each failed direction as an edge.
- **On a VR floor and unsure:** run REACH with that floor's edges list.
- **If the previous turn emitted no call:** this turn's call is the next unchecked ▶ item, copied verbatim.
- **After 2 `run_code` calls in a row:** the next call is `press_buttons`.
- **Never read the same memory entry twice within 30 steps.** The key lines of `vr2f_guide` are summarised in ▶ below. Use that summary.

---

## ▶ NEXT ACTION (Victory Road, at step 9200: VR2F at (25,11))

**Map of known links (verified by warping):**
- VR1F ladder (1,1) leads to VR2F (0,8).
- VR2F (23,7) ↔ VR3F (23,7). This works both ways. VR3F route: (9,8) → (15,4) → (23,7).
- The VR2F ladder at (25,14) leads to VR3F (27,15). **The 2F side has not been reached yet.**
- VR2F (27,7) ↔ VR3F (26,8). **Neither side has been reached.**
- The VR2F **exit** is believed to be at (29,7)/(29,8), in the east area. It has not been reached.
- VR3F (2,0) was the PATH target at 9151–9159. It is **not reached**: the route up from row 2 failed.
- **Guide summary** (stored in `vr2f_guide`): three floors with barriers opened by switches. A boulder on VR3F must be pushed into a **hole**, so that it falls onto a 2F switch.

**Edges per floor.** Pass the list for the **current** floor only.
- **VR2F EDGES:** `[[22,14,23,14],[21,12,21,11],[22,14,22,13],[21,12,22,12],[25,11,25,12]]`
- **VR3F EDGES:** `[[9,2,8,2],[9,2,9,1],[11,2,11,1],[12,2,12,1]]`
  - These are row-2 UP moves that failed at 9153–9166. Treat any other UP from row 2 as untested.

**Do these in order, one call per turn:**

1. Call `process_memory` `update` on `vr2f_facts`:
   - Store both edge lists.
   - Store the warp link list above.
   - Add "VR3F (9,3): exit by DOWN along x=9".
2. **On VR2F, run REACH** `{'edges':VR2F_EDGES}`.
   - If the warp at (25,14), (27,7) or (29,x) is `reached`, PATH to it with `warps_ok`.
   - Otherwise, go to step 3.
3. **On VR2F, run PROBE** `{'edges':VR2F_EDGES,'ignore_obj':True}`.
   - Test at most **4** probes, 2 presses each.
   - If nothing new is reached, go to step 4.
4. **Go to VR3F through (23,7)** using PATH `{'x':23,'y':7,'warps_ok':True}`.
5. **On VR3F:**
   - Run REACH `{'edges':VR3F_EDGES}`.
   - Note every **boulder in `objects`** that is reachable.
   - Make one `SEE:` line naming any hole, which shows as a dark round pit, together with its approximate tile.
6. **On VR3F, run SOKOBAN** `{'bgoal':[HX,HY],'bwarp':True,'edges':VR3F_EDGES,'max':4000}`, using the hole tile.
   - If the hole tile is unknown, run SOKOBAN `{'x':27,'y':15,'warp_stand':True,'max':4000}`.
   - If it does not finish, run it again with the same target and `'x':26,'y':8`.
7. **Execute the plan.**
   - After the boulder falls, diff `objects` and `warps`.
   - Then return to VR2F through (23,7).
   - Run REACH again with the VR2F edges.
8. **If steps 2–7 all fail:** run PROBE on VR3F and test 4 probes.
   - Pay most attention to UP moves out of row 2 at x=13–18 and to the area near (2,0).

---

## ESCAPE TEST (use when stuck on a tile)

1. Press `["DOWN","DOWN"]`, then check the coords.
2. If you did not move, press `["LEFT","LEFT"]`, then `["RIGHT","RIGHT"]`, then `["UP","UP"]`, one direction per call.
3. Each direction that fails becomes an edge, stored in memory that same turn.
4. Each direction that works means you should run REACH from the new tile.

**Never** reason about the terrain instead of pressing. Four presses cost 4 steps. The 9164–9170 essay cost 7 steps and found nothing.

## Procedure for testing a probe

A probe is `(stand, button, target, char)`.

1. Walk to `stand`.
2. Press `button` twice. The first press may only turn you.
3. **If you moved to a tile outside R,** you found a link. Store it, then run REACH.
4. **If the target is a boulder in `objects`,** check whether it moved. If it did, run REACH.
5. **If you did not move,** add an edge, store it, and go to the next probe.

**Wild battles** stop your presses early. A battle interrupting you is **not** a failed move. Run away, then resume the chunk from your current coords.

---

## Progress so far

- **Badges:** 8 of 8. Rival beaten.
- **VR1F** is solved.
- **VR2F:** the SW boulder was put on the switch at (1,16) by pushing the (4,14) boulder R, L, D, L.
  - Exiting the floor resets the boulders, so check `objects` to see whether it is still there.
  - Pushing the (5,5) boulder UP twice wedges it.
- **Now:** finding a way into the VR2F east section, which holds the ladder (25,14), the warp (27,7) and the exit.

**Rules for every Victory Road floor:**
1. If you just changed maps and need to push, re-activate STRENGTH once.
2. Run REACH and take any new reachable warp.
3. Make one `SEE:` scan for switches and holes.
4. Run SOKOBAN with `max` ≤ 4000, then run PROBE.
5. Never repeat a push sequence that memory says wedged.
6. After a switch is pressed or a boulder falls, diff `objects` and `warps`.
7. Fight trainers and heal below 70 HP. Run from wild Pokémon.

**Indigo Plateau:**
1. Heal at the Center.
2. Sell junk.
3. Buy REVIVEs and HYPER POTIONs.
4. Fight the Elite Four. Heal below 90 HP.

---

## Verified facts (general)

- **Activating STRENGTH:** `START`, then `DOWN,A`, then `A` on BLASTOISE, then `A,DOWN,A`, then `A,B,B`.
  - Check the cursor (▶) first.
  - **It lasts until a map change.** A failed push says something about the target, not about STRENGTH.
- **STRENGTH push:** walk into a boulder **listed in `objects`**. One press moves it one tile.
  - Confirm the result in `objects`.
- **Boulders:**
  - Cannot enter ordinary warps or `?` tiles.
  - **Holes are the exception.** They are the goal, so use `bwarp:True`.
  - Pushing a boulder UP into a dead end wedges it.
- **Switches and holes** are visible on screen only.
- **Screen rocks that are absent from `objects`** are walls.
- **Exit/re-enter resets the boulders on that floor.**
- **Wild battle run:** `["DOWN","RIGHT","A"]` from FIGHT, then `A`.
- **Center heal:** `UP×4, A×6`, then `A×5, B×5`.
- **Tool results** appear only once. Copy anything you cannot regenerate to memory that turn.
- **SOKOBAN with the default `max` timed out on VR3F** (9180). Always pass `'max':4000` or less.

**Team:**
- BLASTOISE Lv58, 183 HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
- Weedle and Paras (CUT).

**Status:** Blastoise may be poisoned (140 HP at 9184). If HP is under 100, use a HYPER POTION from the bag. Use an ANTIDOTE or FULL HEAL if you have one.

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
| Stuck on a tile | ESCAPE TEST |
| On a VR floor and unsure | REACH with this floor's edges |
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
3. If PATH fails twice from the same tile, run the ESCAPE TEST.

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
- `{'x':TX,'y':TY,'edges':[],'warp_stand':True,'max':4000}` makes tile (TX,TY) reachable.
- `{'bgoal':[X,Y],'bwarp':True,...}` pushes any boulder onto (X,Y). Use it for a switch or a hole. The goal tile may be a warp or a non-floor tile.
- Optional `'floor'`, `'block'` and `'bblock'` adjust or shrink the model.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];FL=args.get('floor','.~D*IN');WS=args.get('warp_stand',False)
T=(args.get('x',-1),args.get('y',-1));BG=tuple(args['bgoal']) if args.get('bgoal') else None;BW=args.get('bwarp',False)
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
while q and cnt<args.get('max',4000):
    pos,bs,k=q.popleft();cnt+=1;bset=set(bs);r=reach(pos,bset)
    if (BG and BG in bset) or (not BG and T in r):goal=k;break
    for b in bs:
        for (dx,dy),nm in D.items():
            st=(b[0]-dx,b[1]-dy);to=(b[0]+dx,b[1]+dy)
            okto=(to==BG) or (fl(to) and (to not in W or BW))
            if st in r and (st,b) not in EB and (b,to) not in EB and okto and to not in bset and to not in BB:
                nb=tuple(sorted([c for c in bs if c!=b]+[to]))
                if to==BG:prev[('G',nb)]=(k,{'boulder':b,'stand':st,'press':nm,'to':to});goal=('G',nb);break
                nk=(min(reach(st,set(nb))),nb)
                if nk in prev:continue
                BT.add(to);prev[nk]=(k,{'boulder':b,'stand':st,'press':nm,'to':to})
                q.append((st,nb,nk))
        if goal:break
    if goal:break
if goal is None:result={'result':'NO SOLUTION' if not q else 'TIMEOUT','states':cnt,'boulders':B0,'btiles':sorted(BT)[:40]}
else:
    plan=[];k=goal
    while prev[k]:plan.append(prev[k][1]);k=prev[k][0]
    result={'plan':plan[::-1],'pushes':len(plan),'boulders_now':B0}
```

**Interpreting SOKOBAN results:**
- **TIMEOUT:** add `block` tiles to cut off the far parts of the map, or target the boulder nearest the hole. Never just raise `max`.
- **NO SOLUTION:** relax one flag (`bwarp`, `floor`) or test with one press.

**Executing a plan:**
1. Walk to `stand` and press `press`.
2. Confirm in `objects` that the boulder is at `to`.
3. If it did not move, press once more.
4. If it still has not moved, add `to` to `bblock` and re-run SOKOBAN.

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

- **A press beats a theory, every time.** At 9171 one `DOWN` press got off a tile that 7 turns of terrain reasoning could not. Run the ESCAPE TEST before thinking about terrain.
- **Keep edges separate per floor.** At 9165 the agent was confused by VR2F guidance while on VR3F. Always label the edges list with its floor.
- **Do not re-read memory repeatedly.** `vr2f_guide` was read at both 9169 and 9191. Its summary now lives in ▶.
- **Big SOKOBAN searches time out.** Cap them at 4000 states and narrow the board with `block`.
- **A failed move must become an edge immediately**, and it must go in the current floor's list.
- **A failed push says nothing about STRENGTH.** Re-activate it only after a map change.
- **Screen-spotting found the (1,16) switch.** Keep it to one `SEE:` line, then act on it.

*This block is updated over time by the evolution loop.*
