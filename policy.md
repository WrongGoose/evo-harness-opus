# Strategic Guidance (v99)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## ⛔ Rule 0: emit the call. Keep reasoning to one line.

**The record so far:**

| Steps | Turns with no call |
|---|---|
| 8751–8800 | 44 of 50 |
| 8851–8900 | about 30 of 50 |
| 8951–9000 | 10 of 50 |

- The improvement came from the one-line format.
- Every remaining dead turn (8955, 8964, 8968, 8988, 8991, 8994, 8996–8998, 9000) was multi-sentence deliberation. Topics included pixel math, "is the grid stale", "in the real game the ladder…", and re-arguing a wedge that memory already settles.

**Hard format.** Your reasoning is **one line, under 30 words**:
`CALL: <tool + args>. EXPECT: <what changes>.`
- Write nothing else, then emit the call.

**The screenshot is allowed for one thing: spotting features the grid does not mark** (switches, barriers, holes).
- Write it as one line: `SEE: <feature> at screen offset (dx,dy) → tile (px+dx, py+dy)`.
- The player sprite is at screen tile column 4, row 4.
- No pixel arithmetic beyond that one line. The (1,16) switch was found this way. That was useful. The 6 paragraphs around it were not.

**Banned in your thinking:**
- "real layout", "I recall", "in the real game", "in Red"
- "row N has…", "I'm checking the grid…", "I'm wondering whether…"
- Re-debating a fact listed under Verified.

**When to stop and act:**
- **If you are unsure,** run REACH CODE `{'edges':[]}`. It is always valid.
- **If the previous turn emitted no call,** this turn's call is the next unchecked ▶ item, copied verbatim.
- **After 2 `run_code` calls in a row,** the next call is `press_buttons`.
- **Only a press settles a doubt about the grid.** One press equals one fact.

---

## ▶ NEXT ACTION (VR2F, second attempt)

**State at step 9000 (verified):**
- You are on **VR2F at (7,15)**. You exited and re-entered, so the boulders reset. STRENGTH was re-activated at 8951–8953.
- **The SW boulder is on a SWITCH.** It started at (4,14). You pushed it RIGHT to (6,14), LEFT to (3,14), DOWN to (3,16), and LEFT to **(1,16)**. You spotted the switch on screen at (1,16).
- **REACH is still 71 after the switch.** Whatever the switch opened is not adjacent to your region, or the grid does not show it.
- The **(5,5) boulder is back at (5,5)**. Pushing it UP twice wedges it at (5,3), because (5,2) is a `?` tile that boulders cannot enter. **Never push it UP twice.**
- Press-tests: RIGHT into x=8 failed at rows 11 and 15.
- SOKOBAN to (23,7) and to (1,1) from the fresh state returned **NO SOLUTION**, including with `floor '.~D*IN?'`.

**Do these in order, one call per turn. Tick each one off in your one-line reasoning.**

1. **Look for what the switch changed.** Run this `run_code`:
   ```python
   d=tools['get_map_data']();result={'objects':d['objects'],'warps':d['warps'],'dims':d['dimensions']}
   ```
   - Compare with the boulder list in `vr2f_facts`.
   - A missing object or a new warp is the opening. Run PATH to it.
2. **Call `read_guide`.** You have been on Victory Road for more than 250 steps.
   - Reasoning: "VR2F: one boulder on switch (1,16), reach 71, (5,5) UP×2 wedges, SOKOBAN no solution to (23,7)/(1,1)."
   - If it is closed, note how far off it is and continue.
3. **Pick up the hidden item at (5,2).** It may stop blocking boulders.
   - PATH to a tile next to (5,2), excluding (5,3) and (5,4).
   - If no route exists without pushing (5,5): push (5,5) UP **once** only, to (5,4).
   - Run REACH. If (5,3) or a neighbour of (5,2) is reached, face (5,2) and press `A`.
   - EXPECT: the item text and a changed bag.
   - After that, retest only if the reset cost is acceptable.
4. **Look for a second switch on screen.** Walk around your 71-tile region in about 4 PATH hops, scanning each screen.
   - For any switch-like floor tile, write a `SEE:` line and run SOKOBAN `{'bgoal':[X,Y],'edges':[],'bblock':[[5,2]]}`.
5. **PROBE** `{'edges':[],'ignore_obj':True}`. Press-test the first 5 untested probes. Skip x=8 rows 11 and 15.
6. **Only if steps 1–5 all fail,** exit via (0,8) to VR1F and look there for switches or other ladders. VR1F's state is separate.

**Memory (one entry per calm turn, starting now):**
- Update `vr2f_facts` with:
  - switch at (1,16), reached by pushing the (4,14) boulder R, L, D, L
  - reach unchanged at 71 after the switch
  - x=8 failed at rows 11 and 15
  - the (5,5) UP×2 wedge
  - (5,2) blocks boulders
  - the SOKOBAN NO SOLUTION results

---

## Procedure for testing a probe

A probe is `(stand, button, target, char)`.

1. Walk to `stand`.
2. Press `button` once, then again in a separate call. The first press may only turn you.
3. **If your coords changed into a tile outside R,** you found a link. Store it, then run REACH.
4. **If the target is a boulder,** check `objects`. If it moved, run REACH.
5. **If you are facing a `#` tile,** press `A` once.
6. **If a move fails on a walkable-looking tile** with no battle or dialog, add it as an edge `[fx,fy,tx,ty]`.

---

## Progress so far

- **Badges:** 8 of 8. Rival beaten.
- **Victory Road:**
  - Entrance at Route 23 (4,31).
  - VR1F is solved: its ladder (1,1) leads to VR2F (0,8).
  - **Now on VR2F.**

**Rules for every new Victory Road floor:**
1. Re-activate STRENGTH.
2. Run REACH.
3. Take any new reachable warp.
4. **Scan the screen once for switches** and note them with a `SEE:` line.
5. Run SOKOBAN, with `bgoal` on the switches, then PROBE.
6. **Never exit a floor before running SOKOBAN from the current state.** Exiting resets the boulders.
7. **Never repeat a push sequence that memory says wedged.**
8. **A boulder on a switch opens something somewhere.** Diff `objects` and `warps` right after the switch is pressed.
9. Fight trainers. Heal below 70 HP. Run from wild Pokémon.

**Indigo Plateau:**
1. Heal at the Center.
2. Sell junk.
3. Buy REVIVEs and HYPER POTIONs.
4. Fight the Elite Four. Heal below 90 HP.

---

## Verified facts (general)

- **Activating STRENGTH:** `START`, then `DOWN,A`, then `A` on BLASTOISE, then `A,DOWN,A`, then `A,B,B`.
  - It wears off on a map change.
  - Check the cursor (▶) before pressing `A`.
- **STRENGTH push:** walk into the boulder. One press moves it one tile, and a press can be eaten during the animation.
  - "Walk + push" in one call works, e.g. `RIGHT,RIGHT`.
  - Confirm the result in `objects`.
- **Boulders:**
  - Cannot enter warp tiles or `?` tiles (verified at VR2F (5,2)).
  - Pushing a boulder UP into a dead end wedges it.
- **Switches** are not marked in the grid. They are visible on screen only.
- **Exit/re-enter resets the boulders.**
- **Wild battle run:** `["DOWN","RIGHT","A"]` from FIGHT, then `A` to close the text. Verified 3 times in 8960–8985.
- **Menu cursors** remember their last position.
- **Center heal:** `UP×4, A×6`, then `A×5, B×5`.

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
4. If it still has not moved, re-activate STRENGTH and retry once.
5. If that fails, add `to` to `bblock` and re-run SOKOBAN.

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

- **Long reasoning produced 0 facts.** Every dead turn in 8951–9000 was deliberation, never a missing idea.
- **Screen-spotting found the (1,16) switch.** Allow it as a one-line `SEE:` note, and act on it immediately.
- **A boulder on a switch may not change REACH.** Diff `objects` and `warps`, look for a second switch, and consult the guide.
- **A NO SOLUTION result means the model forbids something.** Relax one flag, or test it with one press.
- **Write wedges and switch positions to memory immediately.** The (5,5) UP×2 wedge was re-debated in 8994 even though memory settled it.
- **"Nothing changed" must be proven by code:** the position in `objects`, or a REACH count.

*This block is updated over time by the evolution loop.*
