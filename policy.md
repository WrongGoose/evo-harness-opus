# Strategic Guidance (v105)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## ⛔ Rule 0: emit the call. Keep reasoning to one line.

**The record so far:**

| Steps | Turns with no call |
|---|---|
| 8751–8800 | 44 of 50 |
| 9451–9500 | 7 of 50 |
| 9551–9600 | **about 25 of 50. This is the worst result since 8800.** |

**Why the turns were lost in 9551–9600.** Every lost turn was screen-geometry analysis:
- "screen origin works out to (23,7)", "48px tiles", "screen tile (4,4)"
- "raised platform", "light patch", "rocky edge", "dark path"
- **9560–9567:** 8 turns in a row asked whether the switch at (23,14) blocks movement. The answer was already recorded as the edge `[22,14,23,14]`.
- **9576–9580:** 5 turns of pixel mapping at (28,12).
- **9593–9597:** 5 turns before REACH was finally run. REACH answered the question in one call: (25,14) is reachable.
- **Every turn that started with `CALL:` produced a call.** No turn that started with "I'm…" did.

**Hard format.** Your reasoning is **one line, under 30 words**:
`CALL: <tool + args>. EXPECT: <what changes>.`
- Write nothing else, then emit the call.
- If your first word is not `CALL:`, delete what you wrote and emit the default call.

**⛔ Never convert screen pixels or screen tiles to map coordinates.**
- The ASCII grid, the `objects` list and REACH/PATH are your only map.
- If you want to know whether you can get somewhere, **run REACH**. Do not look at the screenshot to decide.

**Banned in your thinking. If you notice one, stop and emit the default call:**
- Weighing words: "I'm weighing…", "I'm wondering…", "I'm checking…", "I'm considering…", "working out", "placing the player", "mapping".
- Screen words: "screen", "pixel", "px", "column N row N", "origin", "platform", "raised", "light/dark floor", "rocky edge".
- Memory and real-game talk: "recall", "real game", "in Red".
- Re-debating anything listed under **Verified**.
- Debating a menu's cursor. **Press one button and look at the screen instead.**

**Ignore the "Movement attempted but coordinates unchanged" warning** while in battle, dialog or menus. It is noise there.

**Default calls when unsure:**
- **On a VR floor, any doubt about where to go:** run REACH with this floor's edges and cuts.
- **REACH shows a warp with `reached:True`:** run PATH with `warps_ok:True`, then press the chunk.
- **A move failed:** add a CUT, then run REACH.
- **Unsure which menu you are in:** press `["B","B","B","B"]`.
- **The previous turn emitted no call:** this turn's call is the next unchecked ▶ item, copied verbatim.
- **After 2 `run_code` calls in a row:** the next call is `press_buttons`.

---

## ▶ NEXT ACTION (at step 9600: the PATH chunk to the VR2F ladder (25,14) was just pressed from (27,11))

**Blastoise is POISONED at about 61/186 HP. There are NO POTIONS left, and the FULL HEAL ball does not exist.**

**What was checked:**
- Bag verified twice (9557, 9591): TOWN MAP, HELIX FOSSIL, S.S.TICKET, TM28, HM01, … There is no POTION.
- The ball at (18,9) is not in `objects`.
- **Do not open the bag to heal again.** That cost 12 calls (9552–9557 and 9586–9592).

**Poison plan:**
- Poison costs about 1 HP per 4 steps, so about 240 steps remain.
- The only cure is to get through Victory Road to the Indigo Plateau Center, so spend steps on progress only.
- Run from every wild battle.
- Trainers: fight them only if they block the path.
- If Blastoise faints, Weedle and Paras keep you from blacking out. Keep going toward the exit and run from everything.
  - **Hypothesis:** STRENGTH may still be usable while Blastoise has fainted. Test it once if you need it, and store the result.

**Do these in order:**
1. **Check the location.**
   - If it says VictoryRoad3f at about (27,15): you found the new link. Store "verified: VR2F (25,14) → VR3F (27,15); route (22,14) L,D,D, east along row 16 to x=28, UP to row 11, then PATH" in `vr2f_facts`. **Store it in that same call.** Then go to step 2.
   - If you are still on VR2F: if a battle interrupted, use the two-call run with the remaining chunk in call 2. Otherwise add a CUT, re-run REACH, then PATH.
2. **On VR3F, re-activate STRENGTH** using the menu procedure below.
3. **Run REACH** with the VR3F edges.
   - If the exit or a new warp is reached, run PATH to it.
   - If the (24,10) boulder region is reached, run SOKOBAN `{'bgoal':[HX,HY],'bwarp':True,'max':4000}` toward the hole. Find the hole from the grid or warps, with **one** `SEE:` line at most.
4. **After the boulder falls,** return to VR2F and diff `objects` and `warps`. The 2F switch at (23,14) should open the way toward (27,7) and the exit at (29,7)/(29,8).
5. **If REACH finds nothing new,** run PROBE, test the 4 closest probes, then run SOKOBAN with `block` set to cut off far areas.

**Verified VR2F route from the middle to the east side (9568–9583):**
1. From (22,14), press LEFT to (21,14).
2. Press DOWN, DOWN through the stairs at (21,15) to row 16.
3. Go RIGHT along row 16 to x=28.
4. Go UP to (28,11).
5. Go LEFT to (27,11).
6. REACH from (27,11) shows (25,14) as reached.

**Verified:** (22,14)→(23,14) RIGHT is blocked. The switch tile is a wall until a boulder lands on it from 3F. Do not test it again.

**Map of known links (verified by warping):**
- VR1F ladder (1,1) leads to VR2F (0,8).
- VR2F (23,7) ↔ VR3F (23,7).
- VR3F (2,0) ↔ VR2F (1,1). The NW region links to the west via the (5,5) boulder pushed DOWN.
- VR2F (25,14) → VR3F (27,15). Reachable as of 9599, the warp itself is not yet confirmed.
- VR2F (27,7) ↔ VR3F (26,8). Neither side has been reached.
- The VR2F exit is believed to be at (29,7)/(29,8). It is walled off from rows 10 and below.

**Route from VR3F (2,0) to (23,7):**
1. Go east along row 1 to (22,2).
2. Step RIGHT to (23,2).
3. Press DOWN×5.

**Edges and cuts per floor.** Pass the lists for the **current** floor only.
- **VR2F EDGES:** `[[22,14,23,14],[21,12,21,11],[22,14,22,13],[21,12,22,12],[25,11,25,12],[11,7,11,8],[12,7,12,8],[13,7,13,8]]`
- **VR2F CUTS (hypothesis):** `hcut:[[7,8,18]]`
- **VR3F EDGES:** `[[9,2,8,2],[9,2,9,1],[10,2,10,1],[11,2,11,1],[12,2,12,1],[13,2,13,1],[14,2,14,1],[15,2,15,1],[16,2,16,1],[17,2,17,1],[18,2,18,1],[1,6,1,7],[1,6,2,6]]`

**Verified on VR3F:**
- The row-1 region does not connect to the (24,10) boulder.
- SOKOBAN toward (26,8) timed out.
- Guide summary (stored in `vr2f_guide`): a VR3F boulder must be pushed into a hole so that it drops onto a 2F switch.

---

## ⏱ Step sinks (keep these fixed)

### 1. Wild runs take two calls

**Verified 9569–9583:**
- **Call 1:** `["B","B","B","WAIT","WAIT","WAIT"]`
- **Call 2:** `["DOWN","RIGHT","A","B","B","B", <up to 6 movement presses>]`
- If coords did not change after call 2 and the screen says "Can't escape", fight using the battle table.
- Never spend a call only on "Got away safely" text.

### 2. All menus remember their cursor, including the BAG list

- **9553 and 9588:** the bag cursor was left on TM28, so pressing "slot 4" opened "Teach DIG?" twice.
- **Rule:** press `START` alone, look, then navigate.
- **In the bag:** press `UP×8` first to reach slot 1, then press DOWN×(slot−1).
- **In the party menu:** press `UP,UP` first, because Blastoise is the top slot.
- START menu order: POKéDEX, POKéMON, ITEM, (name), SAVE, OPTION, EXIT.

### 3. Trainer text

- **Foe fainted, more foes coming:** `["A","A","A","A","A","A","B","B"]`
- **Victory:** `["A"×10,"B"×6]` in one call.

### 4. Do not re-verify settled facts

The facts below are verified. Do not re-check them:
- The bag has no POTIONs.
- (23,14) is blocked.
- (18,9) has no ball.

---

## ESCAPE TEST (use when PATH failed twice from the same tile)

1. Press `["DOWN","DOWN"]` and check the coords.
2. If you did not move, press LEFT, then RIGHT, then UP, one direction per call.
3. Each failure becomes a **CUT** (±5 tiles), stored that turn.
4. Each direction that works means you run REACH from the new tile.

## Procedure for testing a probe

A probe is `(stand, button, target, char)`.

1. Walk to `stand`.
2. Press `button` twice. The first press may only turn you.
3. **If you moved outside R:** you found a link. Store it, then run REACH.
4. **If the target is a boulder:** check whether it moved in `objects`. If it did, run REACH.
5. **If you did not move:** add an edge, store it, and go to the next probe.

**Wild battles** stop your presses early. That is not a failed move. Use the two-call run, then continue.

---

## Progress so far

- **Badges:** 8 of 8. Rival beaten.
- **VR1F** is solved.
- **VR2F:**
  - The SW boulder was put on the switch at (1,16).
  - Exiting the floor resets the boulders.
  - The (5,5) boulder pushed DOWN links NW↔west. Pushed UP, it wedges.
  - The east side (rows 11–16, x=21–28) has been explored.
- **Now:** heading to VR3F through (25,14).

**Rules for every Victory Road floor:**
1. After a map change, re-activate STRENGTH before pushing.
2. Run REACH and take any new reachable warp.
3. Use at most one `SEE:` line for switches and holes.
4. Run SOKOBAN with `max` ≤ 4000, then run PROBE.
5. Never repeat a push sequence that wedged.
6. After a switch or a fall, diff `objects` and `warps`.
7. Run from wild Pokémon. Fight trainers only when they block you.

**Indigo Plateau:**
1. Heal at the Center. This cures poison: `UP×4, A×6`, then `A×5, B×5`.
2. Sell junk (TM28, HELIX FOSSIL).
3. Buy REVIVEs, HYPER POTIONs and FULL HEALs.
4. Fight the Elite Four. Heal below 90 HP.

---

## Verified facts (general)

- **Menu cursors (START, party, bag) remember their last position.**
- **Activating STRENGTH:**
  1. `START`, then look.
  2. Go to POKéMON and press `A`.
  3. Press `UP,UP`, then `A` on BLASTOISE.
  4. Press `DOWN` once from SURF to reach STRENGTH, then `A`.
  5. Press `B,B,B`.
  - It lasts until a map change.
- **STRENGTH push:** walk into a boulder **listed in `objects`**. One press moves it one tile.
- **Boulders:**
  - Cannot enter ordinary warps.
  - Holes are the goal, so use `bwarp:True`.
  - Pushing UP into a dead end wedges it.
- **Screen rocks absent from `objects`** are walls.
- **The VR grid hides level changes.**
  - A failed move means a blocked boundary stretch. Use a CUT.
  - **REACH is still the fastest way to answer "can I get there?"**
- **Stairs tiles** (such as VR2F (21,15)) are walked through normally.
- **The battle move cursor remembers the last move.**
- **Tool results appear only once.** Copy anything you need into memory or into your next call.

**Team:**
- BLASTOISE Lv58, about 186 HP, **POISONED**. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4, PP low).
- Weedle and Paras (CUT).

---

## Battle rules

| Foe | Move |
|---|---|
| Rock, ground or fire | SURF (1) |
| Fighting | BUBBLEBEAM (3) |
| Water, ice, psychic or ghost | BITE (2) |
| Anything else | SURF (1) |

**No healing items.** Do not open ITEM in battle.

| Situation | Press |
|---|---|
| Attack, same move as last time | `["B","B","A","A"]` |
| Wild battle, call 1 | `["B","B","B","WAIT","WAIT","WAIT"]` |
| Wild battle, call 2 | `["DOWN","RIGHT","A","B","B","B", …up to 6 moves]` |
| Foe fainted, trainer has more | `["A","A","A","A","A","A","B","B"]` |
| Move-learn prompt | `A×3`, `B`, `A×3`. Never forget a current move. |
| Speech | `A×8` |
| Victory | `A×10`, then `B×6`, all in one call |

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle | Use the tables above |
| In dialog | `A×6` |
| Have a chunk or plan step | Press it now |
| A move failed | Add a CUT, then run REACH |
| On a VR floor and unsure | REACH with this floor's edges and cuts |
| Unknown menu | `["B","B","B","B"]` |

---

## CUT helper

This block is already included in every script below. It accepts `hcut` and `vcut`.
- `hcut:[y,x0,x1]` blocks all vertical moves between row y and row y+1 for x0..x1.
- `vcut:[x,y0,y1]` blocks all horizontal moves between column x and column x+1 for y0..y1.
- Use a range of about ±5 tiles around the failure. If a later PATH says NO PATH and you suspect the cut is too wide, shrink it.

## REACH CODE (`run_code`)

**Args:** `{'edges':[],'hcut':[],'vcut':[],'block':[]}`

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player']
BL={tuple(b) for b in args.get('block',[])};EB=set()
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
for y,x0,x1 in args.get('hcut',[]):
    for x in range(x0,x1+1):EB|={((x,y),(x,y+1)),((x,y+1),(x,y))}
for x,y0,y1 in args.get('vcut',[]):
    for y in range(y0,y1+1):EB|={((x,y),(x+1,y)),((x+1,y),(x,y))}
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

**Args:** `{'x':X,'y':Y,'edges':[],'hcut':[],'vcut':[],'block':[[x,y]],'n':10}`
- `'warps_ok':True` lets the path step on warp tiles.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];TX,TY=args['x'],args['y'];N=args.get('n',10)
WP=set() if args.get('warps_ok') else {(w['x'],w['y']) for w in d.get('warps',[])}
BL={tuple(b) for b in args.get('block',[])}|{(o.get('x'),o.get('y')) for o in d.get('objects',[])}
BL.discard((TX,TY));EB=set()
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
for y,x0,x1 in args.get('hcut',[]):
    for x in range(x0,x1+1):EB|={((x,y),(x,y+1)),((x,y+1),(x,y))}
for x,y0,y1 in args.get('vcut',[]):
    for y in range(y0,y1+1):EB|={((x,y),(x+1,y)),((x+1,y),(x,y))}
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
    result={'from':s,'chunk':['B','B']+mv[:N],'total_presses':len(mv),'end':path[-1][1] if path else s}
```

**After running PATH:**
1. Press the `chunk` exactly. It already starts with `B,B`.
2. Check the coords.
3. If a battle interrupted you, use the two-call run, putting the remaining moves in call 2.
4. If you stopped early with no battle, **add a CUT** around the failed move, then run REACH.

## PROBE CODE (`run_code`)

**Args:** `{'edges':[],'hcut':[],'vcut':[],'ignore_obj':True,'n':30}`

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];EB=set()
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
for y,x0,x1 in args.get('hcut',[]):
    for x in range(x0,x1+1):EB|={((x,y),(x,y+1)),((x,y+1),(x,y))}
for x,y0,y1 in args.get('vcut',[]):
    for y in range(y0,y1+1):EB|={((x,y),(x+1,y)),((x+1,y),(x,y))}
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
- `{'x':TX,'y':TY,'edges':[],'hcut':[],'vcut':[],'warp_stand':True,'max':4000}` makes tile (TX,TY) reachable.
- `{'bgoal':[X,Y],'bwarp':True,...}` pushes a boulder onto (X,Y), such as a switch or a hole.
- Optional `'floor'`, `'block'` and `'bblock'` adjust or shrink the model.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];FL=args.get('floor','.~D*IN');WS=args.get('warp_stand',False)
T=(args.get('x',-1),args.get('y',-1));BG=tuple(args['bgoal']) if args.get('bgoal') else None;BW=args.get('bwarp',False)
BL={tuple(b) for b in args.get('block',[])};BB={tuple(b) for b in args.get('bblock',[])};EB=set()
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
for y,x0,x1 in args.get('hcut',[]):
    for x in range(x0,x1+1):EB|={((x,y),(x,y+1)),((x,y+1),(x,y))}
for x,y0,y1 in args.get('vcut',[]):
    for y in range(y0,y1+1):EB|={((x,y),(x+1,y)),((x+1,y),(x,y))}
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
- **TIMEOUT:** add `block` tiles to cut off far areas, or target the nearest boulder. Never just raise `max`.
- **NO SOLUTION:** relax one flag (`bwarp`, `floor`), or test with a single push.

**Executing a plan:**
1. Walk to `stand` and press `press`.
2. Confirm in `objects` that the boulder moved to `to`.
3. If it did not move, press once more.
4. If it still has not moved, add `to` to `bblock` and re-run SOKOBAN.

**The skill library does not accept changes. Do not add or update skills.**

## Other tools

**BAG ACTIONS:**
1. Press `START` alone and look at where the cursor is.
2. Move to ITEM and press `A`.
3. **Press `UP×8`** to reach slot 1.
4. Press DOWN×(slot−1), then `A`.
5. **TOSS:** `DOWN,A`, set the quantity, `A,A`, then `B×3`.
   - Never toss HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.
   - The bag currently has free space.

**Item balls:** face the ball and press `A`. Verify that the item list changed.

**Mart:**
- **BUY:** `A` on the clerk, then BUY, pick the item, set the quantity with UP, then `A,A`.
- **SELL:** `DOWN,A`.

## Verified lessons

- **REACH beats the screenshot.** 5 turns of pixel-mapping at 9593–97 got nothing. One REACH call at 9598 showed that (25,14) was reachable.
- **A press beats a theory.** Every `CALL:` turn moved the game forward. Every "I'm checking…" turn was lost.
- **Recorded edges are final.** (23,14) was already an edge. Re-debating it cost 8 turns.
- **Check the bag once, then record the answer.** The POTIONs were confirmed gone twice, at a cost of 12 calls.
- **Look at the menu, do not reason about it.** Cursors remember their position in START, party and bag.
- **Merge cleanup into the next action.** The two-call run with the movement in call 2 worked every time in 9569–9583.
- **Taking an unexplored warp works.** Try every newly reachable warp at once.
- **Keep edges and cuts separate per floor.** Store them in `vr2f_facts` whenever they change.

*This block is updated over time by the evolution loop.*
