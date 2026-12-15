# Strategic Guidance (v104)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## ⛔ Rule 0: emit the call. Keep reasoning to one line.

**The record so far:**

| Steps | Turns with no call |
|---|---|
| 8751–8800 | 44 of 50 |
| 9251–9300 | 4 of 50 |
| 9351–9400 | 9 of 50 |
| 9451–9500 | **6–7 of 50 (9456, 9466, 9472, 9473, 9475, 9484, 9490).** |

**Why the turns were lost in 9451–9500:**
- **9466:** an essay about whether the party menu cursor wraps. The fix was to press `A` and look, which is what 9467 did.
- **9472–9475:** three essays in a row about poison, "the real sticking point" and the guide. They produced nothing until 9476 wrote `CALL:`.
- **9490:** the line did not start with `CALL:`, and no call was emitted.
- Every turn that started with `CALL:` produced a call.

**Hard format.** Your reasoning is **one line, under 30 words**:
`CALL: <tool + args>. EXPECT: <what changes>.`
- Write nothing else, then emit the call.
- If your first word is not `CALL:`, delete what you wrote and emit the default call.

**Banned in your thinking. If you notice one, stop and emit the default call:**
- Weighing words: "I'm weighing…", "I'm wondering…", "I'm checking whether…", "I'm considering…", "working out", "the real sticking point".
- Memory and real-game talk: "recall", "real game", "in Red".
- Terrain talk: "platform", "elevation", "raised", "upper level", pixels.
- Re-debating anything listed under **Verified**.
- Debating a menu's cursor. **Press one button and look at the screen instead.**

**Ignore the "Movement attempted but coordinates unchanged" warning** while in battle, dialog or menus. It is noise there.

**Default calls when unsure:**
- **A move failed:** add a CUT and run REACH.
- **Unsure which menu you are in:** press `["B","B","B","B"]`, then continue from the overworld.
- **The previous turn emitted no call:** this turn's call is the next unchecked ▶ item, copied verbatim.
- **After 2 `run_code` calls in a row:** the next call is `press_buttons`.

---

## ⏱ Step sinks found in 9451–9500 (fix these)

### 1. Wild runs still took 3 calls every time

This happened 4 times: 9479–81, 9482–85, 9487–89 and 9498–9500.

**Verified:** `["B","B","B","WAIT","WAIT","DOWN","RIGHT","A","WAIT","B"]` **never escapes**. It only clears the intro text, and the cursor is still on FIGHT afterwards. The fallback `["DOWN","RIGHT","A","B","B"]` then escapes every time.

**New two-call method.** Merge the escape with your next movement:
- **Call 1:** `["B","B","B","WAIT","WAIT","WAIT"]`. This clears the intro.
- **Call 2:** `["DOWN","RIGHT","A","B","B","B", <up to 6 movement presses>]`. This runs and walks on in the same call.
  - If coords did not change after call 2, check the screen. If it says "Can't escape", fight using the battle table.

**Never spend a call only on "Got away safely" text.**

Store the result in memory `battle_seq`: "verified: run = call1 B×3+WAIT×3; call2 DOWN,RIGHT,A,B,B,B+moves".

### 2. Menus REMEMBER their cursor position. This cost 6 calls.

**What happened:**
- **9464–9465:** the party cursor was on Weedle, so STRENGTH activation opened Weedle's status screen.
- **9493–9497:** the START cursor was on POKéMON, not ITEM. The "use POTION" sequence opened the party screen, the agent never healed, and then walked off still poisoned.

**Verified: both START-menu and party-menu cursors stay where you last left them.**

**Rule for any menu sequence:**
1. Press `START` **alone**.
2. Look at where the ▶ is.
3. Next call: move to the target row and finish the sequence.

The START menu order is: POKéDEX, POKéMON, ITEM, (name), SAVE, OPTION, EXIT.

**In the party menu, Blastoise is the TOP entry.** Press `UP`, `UP` first to be safe, then `A`.

### 3. Trainer battles used one call per text box

This happened in 9454–9461. Combine the text-clearing presses:
- **Foe fainted, more foes coming:** `["A","A","A","A","A","A","B","B"]`. This clears EXP text and declines the switch.
- **Victory:** `["A"×10,"B"×6]` in **one** call.

### 4. Reading the same memory twice

`bag_slots` was read at 9462 and again at 9492.

**The facts you need are now copied below.** Do not re-read them.

---

## ▶ NEXT ACTION (at step 9500: VR2F (22,7), right after the Onix escape. Blastoise is POISONED at about 76/186 HP)

**Poison drains HP while walking and can make Blastoise faint in the overworld. Healing is first.**

**Bag (verified step 9417, the bag is FULL):**
- slot 1 TOWN MAP, slot 2 HELIX FOSSIL, slot 3 S.S.TICKET
- **slot 4 POTION ×3**
- slot 5 TM28, slot 6 HM01, …
- **There are no HYPER POTIONs.** The old prompt was wrong.

**Do these in order, one call per turn:**

1. **Heal with a POTION.**
   - Press `["B","B","START"]`, then look at where the ▶ is.
   - Move to ITEM and press `A`.
   - Press `DOWN,DOWN,DOWN` (to slot 4), then `A`, then `A` (USE).
   - Press `UP,UP`, then `A` on BLASTOISE, then `A,A`, then `B×4`.
   - Check that HP rose by about 20.
   - Repeat until HP ≥ 120, or until the POTIONs run out.
2. **Pick up the FULL HEAL ball at (18,9).**
   - Use PATH to (19,9) or (18,10), face the ball, and press `A`.
   - The Cooltrainer at (19,8) may battle you first. Fight using the table.
   - **The bag is full.** If the text says "no more room", toss TM28 (slot 5): `START`, ITEM, DOWN×4, `A`, `DOWN,A`, `A,A`, `B×3`. Then pick the ball up again.
   - Confirm the FULL HEAL appears in the bag, then USE it on Blastoise to cure poison.
3. **Update `vr2f_facts`** with:
   - (5,5) boulder pushed DOWN from (5,4) linked NW to the west main area (reach 139, including (0,8)).
   - The menu-cursor rule.
   - The new run method.
4. **REACH** from the VR2F middle: `{'edges':VR2F_EDGES,'hcut':[[7,8,18]]}`.
   - **If (25,14), (27,7) or (29,x) shows `reached`:** run PATH, then press the chunks.
   - **If none is reached:**
     - Run PROBE.
     - Test the 4 closest east-side probes and boulder probes.
     - Then run SOKOBAN with `block` set to cut off the west (x<15) and `max` ≤ 4000, aiming for (25,14) or (27,7).
5. **On VR3F, if you reach the (24,10) boulder region:**
   - Make one `SEE:` line for the hole.
   - Run SOKOBAN `{'bgoal':[HX,HY],'bwarp':True,'max':4000}`.
   - After the boulder falls, diff `objects` and `warps`.

**Map of known links (verified by warping):**
- VR1F ladder (1,1) leads to VR2F (0,8).
- VR2F (23,7) ↔ VR3F (23,7).
- VR3F (2,0) ↔ VR2F (1,1). This is the NW region, now linked to the west via the (5,5) push DOWN.
- The VR2F ladder at (25,14) leads to VR3F (27,15). The 2F side has not been reached.
- VR2F (27,7) ↔ VR3F (26,8). Neither side has been reached.
- The VR2F exit is believed to be at (29,7)/(29,8). It has not been reached.

**Route from VR3F (2,0) to (23,7)**, verified at 9477–9491:
- Go east along row 1 to (22,2).
- The boulder at (22,3) blocks DOWN, so step RIGHT to (23,2).
- Then press DOWN×5.

**Edges and cuts per floor.** Pass the lists for the **current** floor only.
- **VR2F EDGES:** `[[22,14,23,14],[21,12,21,11],[22,14,22,13],[21,12,22,12],[25,11,25,12],[11,7,11,8],[12,7,12,8],[13,7,13,8]]`
- **VR2F CUTS (hypothesis):** `hcut:[[7,8,18]]`
- **VR3F EDGES:** `[[9,2,8,2],[9,2,9,1],[10,2,10,1],[11,2,11,1],[12,2,12,1],[13,2,13,1],[14,2,14,1],[15,2,15,1],[16,2,16,1],[17,2,17,1],[18,2,18,1],[1,6,1,7],[1,6,2,6]]`

**Verified on VR3F:**
- The row-1 region does not connect to the (24,10) boulder.
- SOKOBAN toward (26,8) timed out.
- Guide summary (stored in `vr2f_guide`): a VR3F boulder must be pushed into a hole so that it drops onto a 2F switch.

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

**Wild battles** stop your presses early. That is not a failed move. Use the two-call run, then continue.

---

## Progress so far

- **Badges:** 8 of 8. Rival beaten.
- **VR1F** is solved.
- **VR2F:**
  - The SW boulder was put on the switch at (1,16) by pushing the (4,14) boulder R, L, D, L.
  - Exiting the floor resets the boulders.
  - Pushing the (5,5) boulder **UP** wedges it.
  - Pushing it **DOWN** from (5,4) opens the NW↔west link.
  - The trainer at about (4,3), with Lapras and Lickitung, is beaten.
- **Now:** VR2F middle (22,7), heading east toward (25,14), (27,7) or the exit.

**Rules for every Victory Road floor:**
1. After a map change, re-activate STRENGTH before pushing. Use the START-alone check first.
2. Run REACH and take any new reachable warp.
3. Make one `SEE:` line for switches and holes.
4. Run SOKOBAN with `max` ≤ 4000, then run PROBE.
5. Never repeat a push sequence that wedged.
6. After a switch or a fall, diff `objects` and `warps`.
7. Fight trainers. Run from wild Pokémon.

**Indigo Plateau:**
1. Heal at the Center. This also cures poison.
2. Sell junk.
3. Buy REVIVEs, HYPER POTIONs and FULL HEALs.
4. Fight the Elite Four. Heal below 90 HP.

---

## Verified facts (general)

- **Menu cursors (START and party) remember their last position.**
  - Press `START` alone and look before navigating.
  - Blastoise is the top party slot.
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
- **Switches and holes** are visible on screen only.
- **Screen rocks absent from `objects`** are walls.
- **The VR grid hides level changes.**
  - A failed move means a blocked boundary stretch. Use a CUT.
  - REACH and PATH are optimistic until the cuts are added.
- **The battle move cursor remembers the last move.**
- **One-call wild runs do not work.** Use the two-call run above.
- **Center heal:** `UP×4, A×6`, then `A×5, B×5`.
- **Tool results appear only once.** Copy anything you need into memory or into your next call.

**Team:**
- BLASTOISE Lv58, about 186 HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4, PP low).
- Weedle and Paras (CUT).

---

## Battle rules

| Foe | Move |
|---|---|
| Rock, ground or fire | SURF (1) |
| Fighting | BUBBLEBEAM (3) |
| Water or ice | BITE (2), since STRENGTH PP is low |
| Psychic or ghost | BITE (2) |
| Anything else | SURF (1) or BITE (2) |

| Battle | Heal below |
|---|---|
| Wild | 40 HP |
| Trainer | 70 HP |
| Elite Four | 90 HP |

| Situation | Press |
|---|---|
| Attack, same move as last time | `["B","B","A","A"]` |
| Wild battle, call 1 | `["B","B","B","WAIT","WAIT","WAIT"]` |
| Wild battle, call 2 | `["DOWN","RIGHT","A","B","B","B", …up to 6 moves]` |
| Foe fainted, trainer has more | `["A","A","A","A","A","A","B","B"]` |
| Heal in battle | `DOWN,A` to ITEM, `DOWN×3` to POTION (slot 4), `A`, `A` on Blastoise, `A×3` |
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
3. Press DOWN×(slot−1), then `A`.
4. **USE:** `A`, then `UP,UP`, `A` on BLASTOISE, then `A×4`, then `B×3`.
5. **TOSS:** `DOWN,A`, set the quantity, `A,A`, then `B×3`.
   - Never toss HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.
   - TM28 and HELIX FOSSIL are safe to toss when the bag is full.

**Item balls:** face the ball and press `A`. Verify that the item list changed. "No more room" means toss junk first, then retry.

**Mart:**
- **BUY:** `A` on the clerk, then BUY, pick the item, set the quantity with UP, then `A,A`.
- **SELL:** `DOWN,A`.

## Verified lessons

- **A press beats a theory.** Every turn that began with `CALL:` moved the game forward. Essays about poison, guides or cursors ended with no call.
- **Look at the menu, do not reason about it.** START alone, then navigate. Remembered cursors cost 6 calls at 9464–9497.
- **Merge cleanup into the next action.** Put the run and the movement in one call, and combine victory text into one call.
- **Pushing (5,5) DOWN worked; pushing it UP wedged it.** Try the other directions on a boulder before declaring it a dead end.
- **Taking the unexplored warp worked.** VR3F (2,0) opened a new VR2F region in one call.
- **One failed move means the whole boundary stretch is blocked.** Cut it all at once.
- **Heal before long walks while poisoned.** Only 3 POTIONs remain, so grab the FULL HEAL ball.
- **Keep edges and cuts separate per floor.** Store them in `vr2f_facts` whenever they change.

*This block is updated over time by the evolution loop.*
