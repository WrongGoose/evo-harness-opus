# Strategic Guidance (v95)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## ⛔ Rule 0: emit the call first, think second

In steps 8541–8600, **about 35 of 60 turns emitted no call.** Those turns logged `tool_calls` or `ResponseAdapter`, and every one of them was spent on one of these:
- Reading grid rows by hand.
- Tracing boulder routes by hand.
- Pixel math.
- "Real Victory Road layout" recall.

**None of that produced a single fact.**

Every fact in this window came from a **pressed button** or a **code result**:
- The walk from (5,10) to (5,14).
- The five boulder pushes.

**Format, enforced. The reasoning has at most 2 sentences:**
`ANALYZE: <pos, boulder positions, HP>. PLAN: <call> → expect <change>.` Then emit the call.

- **If you have already named a call, emit it.** Do not re-analyze.
- **If the previous turn emitted no call,** emit the current ▶ NEXT ACTION step verbatim with no analysis.
- **The trigger words "row", "column x=", "pixel", "real map" and "I recall"** mean you must stop and emit the current ▶ step.
- **After 2 `run_code` calls in a row,** the next call must be `press_buttons`.

---

## ▶ NEXT ACTION

**State at step 8600:**
- VR1F, player at (7,16), HP 183/183, STRENGTH active.
- Boulders:
  - The entrance boulder has been pushed (5,15) → (5,16) → (6,16) → (7,16) → (8,16) → **(9,16)**.
  - The others are at (14,2) and (2,10).
- The walkable region from (7,16) now reaches the switch tile area around (17,13).
- `read_guide` is closed. It was checked at 8565 and 8594. Retry it at step ≥8700.

**Key hypothesis (untested):**
- The plain SOKOBAN said "NO SOLUTION, 2 states" because the code forbids the player from standing on warp tiles. Pushing the (9,16) boulder UP needs you to stand at (9,17), which is the bottom row by the entrance.
- The entrance tile (8,17) is where you appear on re-entry without warping back. So standing on bottom-row warp tiles is **probably safe**. Exiting likely needs a further DOWN press off the map edge.

**Do these in order, one per turn:**

1. **SOKOBAN with warp standing allowed:**
   - Call `run_code` with the SOKOBAN CODE and args `{'edges':ELEV,'bgoal':[17,13],'warp_stand':True}`.
   - If it returns a `plan`, go to step 3.
   - If NO SOLUTION, go to step 2 anyway, because the warp test is needed regardless.
2. **Warp-stand test.**
   - Press `["RIGHT","DOWN"]` from (7,16). Expect to reach (8,16) and then (8,17), still on VR1F.
   - **If you are still on VR1F at (8,17):** store "verified: can stand on (8,17) without exiting". Then press `RIGHT` and expect (9,17).
     - If you reach (9,17), press `UP`. Expect the boulder to move from (9,16) to (9,15). This is a push from below.
     - Then re-run SOKOBAN (`warp_stand:True`).
   - **If the location changed to Route 23:** store "verified: stepping onto (8,17) exits". Then press `UP` to re-enter. This puts you at (8,17) and resets the boulders. Then:
     - Re-activate STRENGTH.
     - Run SOKOBAN with `{'edges':ELEV,'bgoal':[17,13],'warp_stand':True}` from (8,17). Your start tile counts as standable.
3. **Execute the plan** one action per turn (see "Executing a plan").
   - When the boulder sits on (17,13), look for a change: dialog, a sound, or a wall tile changing in the grid.
   - Then run REACH with `{'edges':ELEV}` and check `(1,1)_reached`.
4. **If the boulder lands on (17,13) and (1,1) is still unreachable:**
   - Run DIAG with `goal:[1,1]`.
   - Then SOKOBAN `{'x':1,'y':1,'edges':ELEV,'warp_stand':True}`.

**If boulders are wedged and no plan exists:**
- Exit with DOWN from (8,17) or (9,17), then press `UP` to re-enter. This is the verified reset.
- Re-activate STRENGTH, then go back to step 1.

---

## Progress so far

- **Badges:** 8 of 8.
- **Rival:** beaten.
- **Victory Road entrance:** Route 23 (4,31).
  - Exiting VR1F puts you at Route 23 (4,32).
  - Pressing UP from there re-enters at VR1F (8,17).
- **VR1F goal:** the ladder at **(1,1)**.

### VR1F verified facts

- **Edge list.** Each entry is a move forbidden in both directions:
  ```
  ELEV = [[5,9,5,8],[6,9,6,8],[7,9,7,8]]
  ```
- **Column 5 is open:** walking DOWN from (5,10) reaches (5,14) (step 8563). Do **not** add edges on column 5 between y=10 and y=14.
- **Entrance boulder (5,15) pushes, all verified:**
  - DOWN to (5,16).
  - RIGHT ×4 along row 16 to (9,16).
  - (10,16) is a wall, so the boulder stops at (9,16).
- **Pushing it to (9,16) opened the walk route** from (7,16) toward the right region, including the area around (17,13).
- **DIAG at 8566:** `switch_char` at (17,13) is `'.'`, and reach is 69 tiles from (5,14).
- **Reset:** exiting and re-entering resets all boulders (verified).
- **Wedge:** pushing (2,10) UP onto (2,9) wedges it.
- **Learning edges:** whenever a move fails on a walkable-looking tile with no battle or dialog, append `[from_x,from_y,to_x,to_y]` to ELEV.
- **Wild encounters:** about one every 8 steps.
  - Run from them.
  - After any battle, re-run PATH. Never re-press the old chunk.

---

## Verified facts (general)

- **Activating STRENGTH:**
  1. Press `START`. Check that ▶ is on POKéMON, then press `A`.
  2. Press `UP` until ▶ is on BLASTOISE (the top slot), then press `A`.
  3. Press `DOWN,A` to choose STRENGTH (SURF is listed first).
  4. Press `A`, then `B,B`.
  - STRENGTH wears off on a map change.
- **STRENGTH push:** walk into the boulder. One press moves it one tile.
- **Wild battle run:** press `["A","DOWN","RIGHT","A"]`, then `A`.
- **Switch prompt:** press `A` until YES/NO appears, then `DOWN,A`.
- **Menu cursors:** the START menu, party and move cursors all remember their last position. Check ▶ before pressing `A`.
- **Center heal:** `UP×4, A×6`, then `A×5, B×5`.

**Team:**
- BLASTOISE Lv58, 183 HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
- Weedle and Paras (CUT). Neither is useful in battle.

**Bag:** full. About 10 HYPER POTIONs. Money is about $5–8k.

---

## After VR1F

**On every new Victory Road floor:**
1. Re-activate STRENGTH.
2. Run REACH with an empty edge list.
3. If a new warp is reachable, take it with PATH `warps_ok:True`.
4. If not, run DIAG, then SOKOBAN (`warp_stand:True`) to that warp.
5. Fight trainers. Heal below 70 HP.
6. Run from wild Pokémon.

**Indigo Plateau:**
1. Heal at the Center.
2. Sell junk.
3. Buy REVIVEs and HYPER POTIONs with all your money.
4. Fight the Elite Four. Heal below 90 HP.

---

## Battle rules (at most 10 buttons per call)

- **Heal in battle:** press `DOWN,A`, then DOWN (slot − 1) times, then `A`, then `A` on Blastoise, then `A×3`.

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
| Only Weedle or Paras are left | `A×6` |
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
| On VR1F with no plan | The current ▶ step |
| Unneeded menu | `["B","B","B"]` |

---

## DIAG CODE (`run_code`)

**Args:** `{'edges':ELEV,'sw':[17,13],'goal':[1,1],'warp_stand':True}`

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];EB=set();WS=args.get('warp_stand',False)
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
F=args.get('floor','.~D*IN');ch=lambda t:g[t[1]][t[0]] if 0<=t[1]<len(g) and 0<=t[0]<len(g[t[1]]) else '#'
ob=d.get('objects',[]);isb=lambda o:'BOULDER' in str(o).upper()
B0=[(o['x'],o['y']) for o in ob if isb(o)];ST={(o['x'],o['y']) for o in ob if not isb(o)}
W={(w['x'],w['y']) for w in d.get('warps',[])};D=[(1,0),(-1,0),(0,1),(0,-1)]
fl=lambda t:ch(t) in F and t not in ST
def reach(s,bs):
    seen={s};q=deque([s])
    while q:
        c=q.popleft()
        for dx,dy in D:
            n=(c[0]+dx,c[1]+dy)
            if n in seen or n in bs or (c,n) in EB or not fl(n) or (n in W and not WS):continue
            seen.add(n);q.append(n)
    return seen
s=(p['x'],p['y']);R=reach(s,set(B0));bt={}
for b in B0:
    others=set(B0)-{b};seen={(b,s)};q=deque([(b,s)]);tiles={b}
    while q and len(seen)<20000:
        bb,pp=q.popleft();r=reach(pp,others|{bb})
        for dx,dy in D:
            st=(bb[0]-dx,bb[1]-dy);to=(bb[0]+dx,bb[1]+dy)
            if st in r and (st,bb) not in EB and (bb,to) not in EB and fl(to) and to not in others and to not in W:
                k=(to,bb)
                if k not in seen:seen.add(k);tiles.add(to);q.append(k)
    bt[str(b)]=sorted(tiles)
sw=tuple(args.get('sw',[17,13]));G=tuple(args.get('goal',[1,1]))
near=sorted(R,key=lambda t:abs(t[0]-G[0])+abs(t[1]-G[1]))[:5]
result={'pos':s,'switch_char':ch(sw),'btiles':bt,'reach_count':len(R),'near_goal':near,'goal_reached':G in R,'warps':sorted(W)}
```

## PATH CODE (`run_code`)

**Args:** `{'x':X,'y':Y,'edges':ELEV,'block':[[x,y]],'n':10}`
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
- Press the `chunk` exactly, then check the coords.
- If it stopped early with no battle, add the failed move as an edge.

## REACH CODE (`run_code`)

**Args:** `{'edges':ELEV,'block':[]}`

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
warps=[(w['x'],w['y'],w.get('dest_map')) for w in d.get('warps',[]) if (w['x'],w['y']) in seen or adj((w['x'],w['y']))]
result={'pos':s,'reach_count':len(seen),'warps_reachable':warps,'objects':obj,'(1,1)_reached':(1,1) in seen}
```

## SOKOBAN CODE (`run_code`)

**Args:**
- `{'edges':ELEV,'bgoal':[17,13],'warp_stand':True}` puts any boulder onto (17,13).
- `{'x':TX,'y':TY,'edges':ELEV,'warp_stand':True}` makes tile (TX,TY) reachable.
- `warp_stand` lets the **player** stand on warp tiles, such as the bottom entrance row. Boulders still never go onto warps.
- Optional `'floor'` extends the set of characters a boulder or player may stand on.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];FL=args.get('floor','.~D*IN');WS=args.get('warp_stand',False)
T=(args.get('x',-1),args.get('y',-1));BG=tuple(args['bgoal']) if args.get('bgoal') else None
BL={tuple(b) for b in args.get('block',[])};EB=set()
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
            if st in r and (st,b) not in EB and (b,to) not in EB and fl(to) and to not in bset and to not in W:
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

**Executing a plan:** do one action per turn.
1. Run PATH to `stand` with `'edges':ELEV`. Add `'warps_ok':True` if `stand` is a warp tile. Press the chunk.
2. Press `press` once.
3. Check `objects` to confirm the boulder is at `to`.
4. If it did not move, re-activate STRENGTH and retry once. If it still fails, add the edge `[b,to]` and re-run SOKOBAN.
5. If anything is wedged, reset by exiting and re-entering, then re-run SOKOBAN.

**The skill library does not accept changes. Do not add or update skills.**

## Other tools

**BAG ACTIONS:**
1. Press `START`, then ITEM, then `A`.
2. Press DOWN (slot − 1) times, then `A`.
3. **USE:**
   - On a potion: `A`, then `A` on BLASTOISE, then `A×4`, then `B×3`.
   - On a REPEL: `A`, then `A×2`, then `B×3`.
4. **TOSS:** press `DOWN,A`, set the quantity, press `A,A`, then `B×3`.
   - Never toss HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.

**Mart:**
- **BUY:** face the clerk, press `A`, choose BUY, pick the item, set the quantity with UP, then `A,A`.
- **SELL:** choose SELL with `DOWN,A`.

## Verified lessons

- **Physical tests produce facts; hand-tracing produces nothing.** The 5 pushes in steps 8580–8592 did more than 40 analysis turns.
- **A NO SOLUTION result usually means the model forbids something the game allows.** Examples are warp tiles, edges, or unusual floor characters. Relax one assumption with a flag, or test it with a single button press. Do not trace by hand.
- Cave elevation goes into the model as edges, never as blocked tiles.
- Re-entering a floor resets its boulders, so experimenting with pushes is cheap.

## Knowledge management

Write memory only in calm turns, one entry per turn. Store these next:
1. "verified: VR1F col 5 walkable (5,10)→(5,14); edges (5-7,9)-(5-7,8) blocked".
2. "verified: VR1F entrance boulder (5,15) can go DOWN to (5,16), then RIGHT to (9,16); (10,16) is a wall; this opens the walk route to the (17,13) area".
3. The warp-stand test result for (8,17).
4. The VR1F solution once it works.

*This block is updated over time by the evolution loop.*
