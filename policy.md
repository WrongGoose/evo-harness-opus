# Strategic Guidance (v103)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## ⛔ Rule 0: emit the call. Keep reasoning to one line.

**The record so far:**

| Steps | Turns with no call |
|---|---|
| 8751–8800 | 44 of 50 |
| 9251–9300 | 4 of 50 |
| 9351–9400 | **9 of 50 (9360, 9362, 9363, 9366, 9369, 9370, 9372, 9393, 9397). This is a regression.** |

**Why the turns were lost in 9351–9400:**
- Every no-call turn came right after a multi-sentence essay. Those essays were about "raised platform", "elevation", "I'm trying to recall the VR3F layout", or "I'm weighing whether…".
- Turns that started with `CALL:` almost always produced a call.

**Hard format.** Your reasoning is **one line, under 30 words**:
`CALL: <tool + args>. EXPECT: <what changes>.`
- Write nothing else, then emit the call.
- If your first word is not `CALL:`, delete what you wrote and emit the default call.

**Banned in your thinking. If you notice one, stop and emit the default call:**
- pixels, "screen coordinates", "stale", "another floor", "elevation", "upper level", "upper region"
- "raised platform", "platform", "cliff", "enclosed", "lighter area", "row N has…"
- "real game", "in Red", "I recall", "recall", "tracing back", "going back over", "I'm checking…", "I'm wondering…", "I'm weighing…", "I'm considering…"
- Re-debating anything listed under **Verified**.

**Ignore the "Movement attempted but coordinates unchanged" warning** while in battle, dialog or menus. It is noise there.

**Default calls when unsure:**
- **A move failed:** add a CUT (see below) and re-run REACH, not PATH.
- **On a VR floor and unsure:** run REACH with that floor's edges and cuts.
- **If the previous turn emitted no call:** this turn's call is the next unchecked ▶ item, copied verbatim.
- **After 2 `run_code` calls in a row:** the next call is `press_buttons`.

---

## ⏱ Step sinks found in 9351–9400 (fix these)

### 1. Wild runs still took 3 calls every time

This happened 4 times: 9374–76, 9379–81, 9383–85 and 9391–94.

**What happened each time:**
- Call 1, `["B","B","DOWN","RIGHT","A","B","B"]`, only cleared the intro text. The DOWN, RIGHT and A were eaten by the text animation, so the cursor was still on FIGHT.
- Call 2 ran.
- Call 3 cleared "Got away safely".
- **Verified: the old one-call run does NOT work.** Do not use it again.

**New method:**
- **Call 1 (test once):** `["B","B","B","WAIT","WAIT","DOWN","RIGHT","A","WAIT","B"]`
- If you are still on FIGHT after that, the fallback is `["DOWN","RIGHT","A","B","B"]`.
- **Never spend a call only on clearing "Got away safely".** Instead, start your next movement chunk with `"B","B"`. B is harmless in the overworld.
  - Example: `["B","B","RIGHT","RIGHT",…]`
- Store whichever version works as "verified: run sequence = …" in memory `battle_seq`.

### 2. Edge discovery was one tile per 2–3 calls

This happened at VR2F (11..13, 7), in 9386–9400.

**What happened:**
- DOWN failed at x=13, then at 12, then at 11.
- Each failure meant a re-run of PATH, which routed down the very next tile of the same blocked boundary.

**Verified lesson:** on Victory Road the grid does not show ledges or level changes. When DOWN fails between rows y and y+1, the **whole contiguous stretch** of that boundary is usually blocked.

**Rule: on the first failed move, add a CUT for the whole stretch, not a single edge.**
- `hcut:[y,x0,x1]` blocks all vertical moves between row y and row y+1 for x0..x1.
- `vcut:[x,y0,y1]` blocks all horizontal moves between column x and column x+1 for y0..y1.
- Use a range about ±5 tiles around the failure. If a later PATH says NO PATH and you suspect the cut is too wide, shrink it.
- After adding a cut, run **REACH** first, which takes one call.
  - If the target is no longer reachable, run PROBE. Do not run PATH.

### 3. Poisoned at about 98 HP for 100+ steps, and the bag slots were still unrecorded

Poison can make Blastoise faint in the overworld. Healing is **the first item** in the next action list.

### 4. Trainer attack: one call

Use `["B","B","A","A"]`. The move cursor remembers your last move.

---

## ▶ NEXT ACTION (at step 9400: VR2F (13,7), overworld, Blastoise poisoned at ≤98 HP)

**Map of known links (verified by warping):**
- VR1F ladder (1,1) leads to VR2F (0,8).
- VR2F (23,7) ↔ VR3F (23,7).
- **VR3F (2,0) ↔ VR2F (1,1)**, verified at 9367. This is the VR2F NW region.
- The VR2F ladder at (25,14) leads to VR3F (27,15). The 2F side has not been reached.
- VR2F (27,7) ↔ VR3F (26,8). Neither side has been reached.
- The VR2F exit is believed to be at (29,7)/(29,8). It has not been reached.

**Verified on VR3F:**
- The region reached via row 1 (from (20,6)→(20,1), then west) does **not** connect to the boulder at (24,10). PATH reported NO PATH.
- SOKOBAN toward (26,8) timed out.
- Guide summary (stored in `vr2f_guide`): a VR3F boulder must be pushed into a hole so that it drops onto a 2F switch.

**Edges and cuts per floor.** Pass the lists for the **current** floor only.
- **VR2F EDGES:** `[[22,14,23,14],[21,12,21,11],[22,14,22,13],[21,12,22,12],[25,11,25,12],[11,7,11,8],[12,7,12,8],[13,7,13,8]]`
- **VR2F CUTS (hypothesis):** `hcut:[[7,8,18]]`
- **VR3F EDGES:** `[[9,2,8,2],[9,2,9,1],[10,2,10,1],[11,2,11,1],[12,2,12,1],[13,2,13,1],[14,2,14,1],[15,2,15,1],[16,2,16,1],[17,2,17,1],[18,2,18,1],[1,6,1,7],[1,6,2,6]]`

**Do these in order, one call per turn:**

1. **Get the bag slots.**
   - Run `run_code`: `print([l for l in tools['get_game_state']()['state_text'].split('\n') if any(k in l.upper() for k in ('POTION','ANTIDOTE','HEAL','REVIVE'))])`
   - If that prints nothing, press `START`, `DOWN`, `A` and read the list once from the screen.
2. **Store `bag_slots` in memory** using `process_memory` `add`, for example "HYPER POTION=slot N, ANTIDOTE/FULL HEAL=slot M".
3. **Heal.**
   - Use `START`, `DOWN`, `A`, then DOWN×(N−1), then `A`, `A`, `A`, `A`, `A`, `B`, `B`, `B`, `B` for a HYPER POTION.
   - Repeat the same way for the ANTIDOTE if you have one.
   - Check that HP rose. If it did not, the slot is wrong: re-read the bag.
4. **Update `vr2f_facts`** with the edge lists, the cuts and the new (2,0)↔(1,1) link.
5. **REACH** `{'edges':VR2F_EDGES,'hcut':[[7,8,18]]}`.
   - **If (25,14), (27,7) or (29,x) shows `reached`:** run PATH to it with the same edges and cuts, then press the chunks. Start each chunk with `"B","B"`.
   - **If none is reached:** run PROBE `{'edges':VR2F_EDGES,'hcut':[[7,8,18]]}` and test the 4 closest probes. Prefer probes on the east side and probes into boulders.
6. **If this NW region is a dead end:**
   - Go back through (1,1) to VR3F.
   - Then go back via (23,7) to the VR2F middle, which earlier REACH covered.
   - Run SOKOBAN there with `block` set to cut off the far west, and `max` ≤ 4000, aiming for (25,14) or (27,7).
7. **On VR3F, if you reach the (24,10) boulder region:**
   - Make one `SEE:` line for the hole.
   - Run SOKOBAN `{'bgoal':[HX,HY],'bwarp':True,'max':4000}`.
   - After the boulder falls, diff `objects` and `warps`.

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
3. **If you moved outside R,** you found a link. Store it, then run REACH.
4. **If the target is a boulder,** check whether it moved in `objects`. If it did, run REACH.
5. **If you did not move,** add an edge, store it, and go to the next probe.

**Wild battles** stop your presses early. That is not a failed move. Run away, then re-run PATH.

---

## Progress so far

- **Badges:** 8 of 8. Rival beaten.
- **VR1F** is solved.
- **VR2F:**
  - The SW boulder was put on the switch at (1,16) by pushing the (4,14) boulder R, L, D, L.
  - Exiting the floor resets the boulders.
  - Pushing the (5,5) boulder UP twice wedges it.
- **Now:** in the VR2F NW region (entered from VR3F (2,0)), trying to reach the east part of the floor.

**Rules for every Victory Road floor:**
1. After a map change, re-activate STRENGTH before pushing.
2. Run REACH and take any new reachable warp.
3. Make one `SEE:` line for switches and holes.
4. Run SOKOBAN with `max` ≤ 4000, then run PROBE.
5. Never repeat a push sequence that wedged.
6. After a switch or a fall, diff `objects` and `warps`.
7. Fight trainers. Run from wild Pokémon.

**Indigo Plateau:**
1. Heal at the Center. This also cures poison.
2. Sell junk.
3. Buy REVIVEs and HYPER POTIONs.
4. Fight the Elite Four. Heal below 90 HP.

---

## Verified facts (general)

- **Activating STRENGTH:** `START`, then `DOWN,A`, then `A` on BLASTOISE, then `A,DOWN,A`, then `A,B,B`.
  - Check the cursor first.
  - It lasts until a map change.
- **STRENGTH push:** walk into a boulder **listed in `objects`**. One press moves it one tile.
- **Boulders:**
  - Cannot enter ordinary warps.
  - Holes are the goal, so use `bwarp:True`.
  - Pushing UP into a dead end wedges it.
- **Switches and holes** are visible on screen only.
- **Screen rocks absent from `objects`** are walls.
- **The VR grid hides level changes.**
  - A failed move means a blocked boundary stretch. Use a CUT.
  - REACH and PATH are optimistic until the cuts are added.
- **The battle move cursor remembers the last move.**
- **The old one-call run (`B,B,DOWN,RIGHT,A,B,B`) fails.** The menu inputs get eaten by the intro text.
- **Center heal:** `UP×4, A×6`, then `A×5, B×5`.
- **Tool results appear only once.** Copy anything you need to memory that turn.

**Team:**
- BLASTOISE Lv58, about 186 HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
- Weedle and Paras (CUT).

**Bag:** full, about 10 HYPER POTIONs. Slots are unrecorded until step 2 above is done.

---

## Battle rules (at most 10 buttons per call)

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
| Attack, same move as last time | `["B","B","A","A"]` |
| Wild battle (start) | `["B","B","B","WAIT","WAIT","DOWN","RIGHT","A","WAIT","B"]` |
| Wild battle, cursor still on FIGHT | `["DOWN","RIGHT","A","B","B"]` |
| After escaping | Next movement chunk starts with `"B","B"` |
| Heal in battle | `DOWN,A`, then DOWN×(slot−1), then `A`, `A` on Blastoise, `A×3` |
| "Will you switch?" | `B` |
| Move-learn prompt | `A×3`, `B`, `A×3`. Never forget a current move. |
| Speech | `A×8` |
| Faint, EXP or level-up text | `A×6` |
| Victory | `A×10`, then `B×8` |

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle | Use the tables above |
| In dialog | `A×6` |
| Have a chunk or plan step | Press it now |
| A move failed | Add a CUT, then run REACH |
| On a VR floor and unsure | REACH with this floor's edges and cuts |
| Unneeded menu | `["B","B","B"]` |

---

## CUT helper

This block is already included in every script below. It accepts `hcut` and `vcut`.

```python
for y,x0,x1 in args.get('hcut',[]):
    for x in range(x0,x1+1):EB|={((x,y),(x,y+1)),((x,y+1),(x,y))}
for x,y0,y1 in args.get('vcut',[]):
    for y in range(y0,y1+1):EB|={((x,y),(x+1,y)),((x+1,y),(x,y))}
```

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
3. If a battle interrupted you, run away, then re-run PATH.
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

**BAG ACTIONS** (use the slot numbers stored in `bag_slots`):
1. `START`, then `DOWN` to ITEM, then `A`.
2. DOWN×(slot−1), then `A`.
3. **USE:** `A`, then `A` on BLASTOISE, then `A×4`, then `B×3`.
4. **TOSS:** `DOWN,A`, set the quantity, `A,A`, then `B×3`.
   - Never toss HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.

**Mart:**
- **BUY:** `A` on the clerk, then BUY, pick the item, set the quantity with UP, then `A,A`.
- **SELL:** `DOWN,A`.

## Verified lessons

- **A press beats a theory.** Every turn that began with `CALL:` moved the game forward. Every essay about platforms or elevation ended with no call.
- **Taking the unexplored warp worked.** VR3F (2,0) opened a new VR2F region in one call, after a timed-out SOKOBAN at 9361.
- **One failed move means the whole boundary stretch is blocked.** Cut it all at once, and do not re-run PATH tile by tile, which cost 14 steps in 9386–9400.
- **Fold the cleanup into the next action.** Put `B,B` at the start of movement chunks instead of using a separate call.
- **Heal and record the bag slots before long exploration while poisoned.**
- **Keep edges and cuts separate per floor.** Store them in `vr2f_facts` whenever they change.

*This block is updated over time by the evolution loop.*
