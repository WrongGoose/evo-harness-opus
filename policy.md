# Strategic Guidance (v98)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## ⛔ Rule 0: emit the call. Do not think about the image.

**The record so far:**
- In steps 8851–8900, **about 30 of 50 turns emitted no call** (logged as `ResponseAdapter` / `tool_calls`).
- In steps 8751–8800, 44 of 50 turns emitted no call.
- Every dead turn was long reasoning about rows, walls, "the real layout" or hidden items.
- **Every fact you have came from a call.** None came from that reasoning.

**Hard format.** Your reasoning is **one line, under 30 words**:
`CALL: <tool + args>. EXPECT: <what changes>.`
- Write nothing else, then emit the call.
- Long reasoning gets cut off before the call is emitted (step 8898 was truncated mid-sentence). Short reasoning is the only way to keep the call.

**Banned in your thinking.** If you notice any of these, stop and emit the current ▶ call verbatim:
- screenshot, screen, pixel, platform, stairs, cliff
- "real layout", "I recall", "in Red"
- "row N has…", "I'm checking the grid…"

**When to stop and act:**
- **If you are unsure,** run REACH CODE `{'edges':[]}`. It is always valid.
- **If the previous turn emitted no call,** this turn's call is the next unchecked ▶ item, copied verbatim.
- **After 2 `run_code` calls in a row,** the next call is `press_buttons`.
- **The grid can be wrong.** Only a press settles it. One press equals one fact.

---

## ▶ NEXT ACTION (VR2F)

**State at step 8900 (verified):**
- **VR1F is solved.** Its ladder led to **VR2F**, arriving at **(0,8)**. That tile is the warp back to VR1F.
- STRENGTH is active on VR2F (re-activated at 8860–8864).
- From the start state, REACH reaches 71 tiles, and the only reachable warp is the one back to VR1F.
- From the start state, SOKOBAN to (23,7) with `warp_stand` returned **NO SOLUTION** after 213 states.

**The (5,5) boulder (tested twice now):**
- Pushing (5,5) UP twice puts it at (5,3), with the player at (5,4).
- The boulder **cannot** go from (5,3) to (5,2). That failed twice (8883, 8887). (5,2) is a `?` hidden-item tile and the NPC is at (4,2).
- **Verified: pushing (5,5) UP twice is a dead end.** Do not do it again after a reset.

**Current position:** (5,4), with the boulder at (5,3). Before exiting, find out what this new position opens up.

**Do these in order, one call per turn:**

1. **REACH** `{'edges':[]}` from (5,4).
   - EXPECT: `reach_count` differs from 71.
   - Read the `warps` list. Any warp with `reached: True` other than the VR1F one goes to step 2.
2. **If a new warp is reached:** run PATH `{'x':wx,'y':wy,'warps_ok':True}`, press the chunk, and step onto it.
3. **SOKOBAN from the current state, without exiting.** Try each unreached warp in the REACH `warps` list, nearest first:
   `{'x':wx,'y':wy,'edges':[],'warp_stand':True,'bblock':[[5,2]]}`
   - If it finds a plan, execute it.
4. **PROBE** `{'edges':[],'ignore_obj':True}`.
   - It shows which boulders border R and what lies beyond them (U).
   - Press-test the first 5 probes, using the PROBE procedure below.
5. **Reset only if steps 1–4 all fail:**
   1. Walk to (0,8) and step onto it. EXPECT: VR1F.
   2. Take the ladder back up.
   3. Re-activate STRENGTH.
   4. Run SOKOBAN from the fresh state with `'bblock':[[5,2]]`, targeting each unreached warp in turn.
   5. If every target says NO SOLUTION, relax the model one flag at a time: `'floor':'.~D*IN?'`, then `'max':120000`.
   6. Test the first push of any plan by pressing. **Do not push (5,5) UP twice.**
6. **If still stuck after about 150 steps on VR2F,** call `read_guide` with a summary of what you have tried.

**Memory, in calm turns only (one entry per turn):**
- `vr2f_facts`: entry at (0,8); the (5,5) UP-twice wedge; (5,2) is not boulder-floor; the SOKOBAN results by target.
- `vr1f_solution`: VR1F is solved; its ladder (1,1) leads to VR2F (0,8).

---

## Procedure for testing a probe

A probe is `(stand, button, target, char)`.

1. Walk to `stand`. Use PATH, or direct presses if it is 1–2 tiles away.
2. Press `button` once, then again in a separate call. The first press may only turn you.
3. **If your coords changed into a tile outside R,** you found a link. Store it, then run REACH.
4. **If the target is a boulder,** check `objects`. If the boulder moved, run REACH.
5. **If you are facing a `#` tile,** also press `A` once.
6. **When a move fails on a walkable-looking tile** with no battle or dialog, add it as an edge `[fx,fy,tx,ty]`.

---

## Progress so far

- **Badges:** 8 of 8. Rival beaten.
- **Victory Road:**
  - Entrance at Route 23 (4,31).
  - VR1F is solved.
  - **Now on VR2F.**

**Rules for every new Victory Road floor:**
1. Re-activate STRENGTH.
2. Run REACH `{'edges':[]}`.
3. Take any new reachable warp with PATH `warps_ok:True`.
4. Otherwise run SOKOBAN, then PROBE.
5. **Never exit a floor before running SOKOBAN from the current state.** Exiting resets every boulder.
6. **Never repeat a push sequence that memory says wedged.**
7. Fight trainers. Heal below 70 HP. Run from wild Pokémon.

**Indigo Plateau:**
1. Heal at the Center.
2. Sell junk.
3. Buy REVIVEs and HYPER POTIONs with all your money.
4. Fight the Elite Four. Heal below 90 HP.

---

## Verified facts (general)

- **Activating STRENGTH:** `START`, then `DOWN,A` (POKéMON), then `A` on BLASTOISE, then `A,DOWN,A` (STRENGTH), then `A,B,B`.
  - It wears off on a map change.
  - Check where the cursor (▶) is before pressing `A`.
- **STRENGTH push:** walk into the boulder. One press moves it one tile, and a press can be eaten during the push animation. Confirm the result in `objects`.
- **Boulders:**
  - Cannot be pushed onto warp tiles.
  - Cannot be pushed onto `?` hidden-item tiles. Verified on VR2F at (5,2).
  - Pushing a boulder UP into a dead end wedges it.
- **Exit/re-enter resets the boulders.** Verified many times.
- **Wild battle run:** `["A","DOWN","RIGHT","A"]`, then `A`.
- **Menu cursors** remember their last position.
- **Center heal:** `UP×4, A×6`, then `A×5, B×5`.

**Team:**
- BLASTOISE Lv58, 183 HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
- Weedle and Paras (CUT). Neither is useful in battle.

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
| Move-learn prompt | `A×3`, `B`, `A×3`. Never forget any of the 4 current moves. |
| NPC or trainer speech | `A×8` |
| Item received | `A,A,B×4` |
| Faint, EXP or level-up text | `A×6` |
| Victory | `A×10`, then `B×8` |

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle | Attack using the table, or run if the foe is wild |
| In dialog | `A×6` |
| Have a chunk or plan step | Press it now |
| On a VR floor and unsure | REACH `{'edges':[]}` |
| Unsure whether a move works | Press that direction twice and read the coords |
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

**After running PATH:** press the `chunk` exactly, then check the coords. If you stopped early with no battle, add the failed move as an edge.

## PROBE CODE (`run_code`)

**Args:** `{'edges':[],'ignore_obj':True,'n':30}`
- `ignore_obj:True` makes U the set of tiles that would be reachable if the boulders and NPCs were gone.
- `border_objects` lists the objects that touch your region.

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
        if n in R or not ok(n):continue
        if n in OB or n in U or n2 in U or any((n[0]+a,n[1]+b) in U for a,b in DD):
            pr.append((t,nm,n,'OBJ' if n in OB else g[n[1]][n[0]]))
pr.sort(key=lambda x:abs(x[0][0]-s[0])+abs(x[0][1]-s[1]))
bo=[o for o in OB if any((o[0]+a,o[1]+b) in R for a,b in DD)]
result={'pos':s,'R':len(R),'U':len(U),'probes':pr[:args.get('n',30)],'border_objects':bo,'U_sample':sorted(U)[:15]}
```

## SOKOBAN CODE (`run_code`)

**Args:**
- `{'x':TX,'y':TY,'edges':[],'warp_stand':True,'bblock':[[5,2]]}` makes tile (TX,TY) reachable.
- `{'bgoal':[X,Y],...}` pushes any boulder onto (X,Y).
- `bblock` lists tiles that boulders may not enter but the player may.
- Optional `'floor'` and `'max'` relax the model.
- If you lose the plan mid-execution, re-run it from the current state. It is cheap.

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
1. Walk to `stand`. You may combine a short walk and its push into one press call.
2. Press `press` once.
3. Confirm in `objects` that the boulder is at `to`.
4. If it did not move, press once more, since the push animation can eat a press.
5. If it still has not moved, re-activate STRENGTH and retry once.
6. If that fails, add `to` to `bblock` and re-run SOKOBAN.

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
- **SELL:** choose SELL with `DOWN,A`.

## Verified lessons

- **Long reasoning produced 0 facts and dozens of dead turns.** Every fact came from a press or a code result.
- **A NO SOLUTION result means the model forbids something.** Relax one flag (`floor`, `warp_stand`, `edges`, `max`), or test it with one press.
- **Before exiting a floor to reset it, run REACH and SOKOBAN from the current boulder state.** A wedged state may still open a new area.
- **Write a wedge into memory immediately,** so you never repeat the same push after a reset. The (5,5) UP×2 wedge was repeated on VR2F.
- **"Nothing changed" must be proven by code:** the position in `objects`, or a REACH count.

*This block is updated over time by the evolution loop.*
