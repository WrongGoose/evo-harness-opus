# Strategic Guidance (v97)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## ⛔ Rule 0: the call comes first and the screenshot is not evidence

**The record so far:**
- In steps 8751–8800, **about 44 of 50 turns emitted no call.** Those turns logged `tool_calls` or `ResponseAdapter`.
- Every one of those dead turns was spent reading the screenshot: pixel sizes, "screen tile (4,4)", "stairs at (7,7)", "dark band", "raised platform", "boulders at (9,10)", and "real VR1F layout".
- **Those 44 turns produced zero facts.**
- The only facts in the window came from calls:
  - The 8751 press test showed that UP from (5,9), (6,9) and (7,9) is still blocked with the boulder on the switch.
  - The 8762 REACH `{'edges':[]}` call showed that (1,1) is reachable if the edges are ignored, with 183 tiles reached against 71.

**Hard format.** Your reasoning is **one line**:
`CALL: <tool + args>. EXPECT: <what changes>.`
- Write nothing else, then emit the call.
- You do **not** describe the screenshot.
- You do **not** convert pixels to tiles.
- You do **not** recall the "real" game.

**Banned words.** If any of these appear in your thinking, stop and emit the current ▶ call:
- screenshot, screen, pixel, 48px, origin
- platform, dark band, stairs, cliff
- real map, real layout, I recall, in Red

**When to stop and act:**
- **If you are unsure what to do,** run PROBE CODE `{'edges':ELEV}`. It is always a valid call.
- **If the previous turn emitted no call,** this turn's call is the next unchecked ▶ item, copied verbatim.
- **After 2 `run_code` calls in a row,** the next call must be `press_buttons`.
- **The map grid can be wrong.** It does not mark every stair or passable tile. Only a button press settles that. One press equals one fact.

---

## ▶ NEXT ACTION

**State at step 8800 (verified):**
- VR1F, player at (7,9), HP 183/183.
- **Boulder A is on the switch at (17,13)**, confirmed in `objects`.
- The other boulders are at (14,2) and (2,10).
- UP is blocked from (5,9), (6,9) and (7,9), even with the switch pressed.
- REACH with ELEV reaches 71 tiles. With `edges:[]` it reaches 183 and includes (1,1).
- **Conclusion:** the grid hides the real connection between the lower region (R) and the upper region (U). Find it by **pressing into every boundary tile**, not by reasoning.
- `read_guide` was already called at 8767 and 8788. Do **not** call it again unless its last message named a step count that has now passed.

**Do these in order, one call per turn:**

1. **Run PROBE CODE** `{'edges':ELEV,'n':30}`. It returns `probes` as a list of `(stand, button, target, char)`, nearest first.
2. **Test each probe in order:**
   1. Walk to `stand`. Use PATH `{'x':..,'y':..,'edges':ELEV,'warps_ok':True}`, or press the moves directly if `stand` is 1–2 tiles away.
   2. Press `button` **once**. Then press it a second time in a separate call. The first press may only turn you to face that way.
   3. If your coords changed into a tile outside R, **you found the link**. Store it in memory, then run REACH `{'edges':ELEV}` and go to step 4.
   4. If your coords did not change, mark that probe as failed in your one-line reasoning and move on to the next probe.
   5. If you are facing a `#` tile, also press `A` once. It may be a sign, a hidden switch, or an object.
3. **If every probe fails, run these physical tests:**
   1. **Boulder (2,10).** Run SOKOBAN `{'x':1,'y':1,'edges':ELEV,'warp_stand':True}`. If it finds a plan, execute it.
   2. **Boulder (14,2).** Check whether it is reachable. Run SOKOBAN with `'block':[]` and `bgoal` set to any tile that the PROBE `U` list shows as adjacent.
   3. **Persistence test, only now:**
      1. Exit with DOWN from (8,17), which takes you to Route 23 (4,32).
      2. Press `UP` to re-enter.
      3. Run REACH `{'edges':[]}` and REACH `{'edges':ELEV}`.
      4. Run PROBE again. The switch state may persist even though the boulders reset.
4. **Once (1,1) is reachable:** run PATH to (1,1) with `'warps_ok':True`, press the chunk, then take the ladder.

**Store progress.** Record tested probes in memory as `vr1f_probes_tested`, one update per 5 probes, so that you never re-test the same one.

---

## PROBE CODE (`run_code`): finds every boundary press worth testing

**Args:** `{'edges':ELEV,'n':30}`

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];EB=set()
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
OB={(o['x'],o['y']) for o in d.get('objects',[])}
ok=lambda t:0<=t[1]<len(g) and 0<=t[0]<len(g[t[1]])
def reach(s,eb):
    seen={s};q=deque([s])
    while q:
        c=q.popleft()
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            n=(c[0]+dx,c[1]+dy)
            if n in seen or n in OB or (c,n) in eb or not ok(n) or g[n[1]][n[0]] not in '.~D*WI':continue
            seen.add(n);q.append(n)
    return seen
s=(p['x'],p['y']);R=reach(s,EB);R2=reach(s,set());U=R2-R
DD={(1,0):'RIGHT',(-1,0):'LEFT',(0,1):'DOWN',(0,-1):'UP'};pr=[]
for t in R:
    for (dx,dy),nm in DD.items():
        n=(t[0]+dx,t[1]+dy);n2=(n[0]+dx,n[1]+dy)
        if n in R or not ok(n):continue
        if n in U or n2 in U or any((n[0]+a,n[1]+b) in U for a,b in DD):
            pr.append((t,nm,n,g[n[1]][n[0]]))
pr.sort(key=lambda x:abs(x[0][0]-s[0])+abs(x[0][1]-s[1]))
result={'pos':s,'R':len(R),'U':len(U),'probes':pr[:args.get('n',30)],'U_sample':sorted(U)[:15]}
```

**If `probes` contains only the 3 ELEV edges,** re-run with `'n':60` after you change the probe rule. Then also probe every `#` tile that touches R and lies within 3 tiles of any U tile. Press into each one once.

---

## Progress so far

- **Badges:** 8 of 8.
- **Rival:** beaten.
- **Victory Road entrance:** Route 23 (4,31).
  - Exiting VR1F puts you at Route 23 (4,32).
  - Pressing `UP` from there re-enters at VR1F (8,17).
- **VR1F goal:** the ladder at **(1,1)**.

### VR1F verified facts

- **Edge list.** Each entry is a move that failed in a physical test:
  ```
  ELEV = [[5,9,5,8],[6,9,6,8],[7,9,7,8]]
  ```
  - These edges are still blocked after the switch (verified at 8751).
- **Warp tiles (8,17) and (9,17):** the player can stand on both. A further DOWN press exits. Boulders may not be pushed onto them.
- **Reaching the switch:** boulder A went from the entrance (5,15) to (17,13) using SOKOBAN `{'edges':ELEV,'bgoal':[17,13],'warp_stand':True}`, an 18-push plan.
- **Reset:** exiting and re-entering resets all boulders (verified twice). Whether the switch state persists is untested.
- **Wedge:** pushing (2,10) UP onto (2,9) wedges it.
- **Learning edges:** whenever a move fails on a walkable-looking tile with no battle or dialog, append `[from_x,from_y,to_x,to_y]` to ELEV.
- **Wild encounters:** about one every 8 steps. Run from them, then re-read your position and `objects`.

---

## Verified facts (general)

- **Activating STRENGTH:**
  1. Press `START`, then `DOWN,A` to open POKéMON. Check ▶ first.
  2. Press `A` on BLASTOISE (the top slot).
  3. Press `DOWN,A` to choose STRENGTH.
  4. Press `A`, then `B,B`.
  - STRENGTH wears off on a map change.
- **STRENGTH push:** walk into the boulder. One press moves it one tile.
- **Wild battle run:** press `["A","DOWN","RIGHT","A"]`, then `A` on "Got away safely".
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
2. Run REACH `{'edges':[]}`.
3. If a new warp is reachable, take it with PATH `warps_ok:True`.
4. If not, run PROBE, then SOKOBAN (`warp_stand:True`) to that warp.
5. **Never leave a floor right after solving a puzzle on it.** Exiting resets the boulders.
6. Fight trainers. Heal below 70 HP.
7. Run from wild Pokémon.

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
| NPC or trainer speech | `A×8` |
| Item received | `A,A,B×4` |
| Faint, EXP or level-up text | `A×6` |
| Victory | `A×10`, then `B×8` |

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle | Attack using the table, or run if the foe is wild |
| In dialog | `A×6` |
| Have a probe, chunk or plan step | Press it now |
| On VR1F and unsure | PROBE CODE `{'edges':ELEV}` |
| Unsure whether a move or barrier works | Press that direction twice and read the coords |
| Unneeded menu | `["B","B","B"]` |

---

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

**After running PATH:** press the `chunk` exactly, then check the coords. If it stopped early with no battle, add the failed move as an edge.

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

## GRID CODE (`run_code`): snapshot and diff

**Args:**
- `{}` returns a snapshot.
- `{'base': <grid list from the snapshot>}` returns the changed tiles.

```python
d=tools['get_map_data']();g=d['grid'];b=args.get('base')
ob=[(o['x'],o['y'],str(o.get('sprite',o.get('name','')))) for o in d.get('objects',[])]
if not b:result={'grid':g,'objects':ob,'pos':(d['player']['x'],d['player']['y'])}
else:
    df=[]
    for y in range(len(g)):
        for x in range(len(g[y])):
            o=b[y][x] if y<len(b) and x<len(b[y]) else '?'
            if o!=g[y][x]:df.append((x,y,o,g[y][x]))
    result={'diff':df,'n':len(df),'objects':ob}
```

## SOKOBAN CODE (`run_code`)

**Args:**
- `{'edges':ELEV,'bgoal':[X,Y],'warp_stand':True}` pushes any boulder onto (X,Y).
- `{'x':TX,'y':TY,'edges':ELEV,'warp_stand':True}` makes tile (TX,TY) reachable.
- Optional `'floor'` extends the set of characters a boulder or player may stand on.
- If you lose the plan mid-execution, re-run it from the current state. It is cheap.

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

**Executing a plan:**
1. Walk to `stand`. You may combine a short walk and its push into one press call.
2. Press `press` once.
3. Check `objects` to confirm the boulder is at `to`.
4. If it did not move, re-activate STRENGTH and retry once. If it still fails, add the edge and re-run SOKOBAN.

**The skill library does not accept changes. Do not add or update skills.**

## Other tools

**BAG ACTIONS:**
1. Press `START`, then ITEM, then `A`.
2. Press DOWN (slot − 1) times, then `A`.
3. **USE on a potion:** `A`, then `A` on BLASTOISE, then `A×4`, then `B×3`.
4. **TOSS:** press `DOWN,A`, set the quantity, press `A,A`, then `B×3`.
   - Never toss HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.

**Mart:**
- **BUY:** face the clerk, press `A`, choose BUY, pick the item, set the quantity with UP, then `A,A`.
- **SELL:** choose SELL with `DOWN,A`.

## Verified lessons

- **Screenshot analysis has produced 0 facts in more than 60 turns.** Physical presses and code results produced every fact.
- **A gap between REACH with edges and REACH with no edges means the grid is lying somewhere.** Find where by pressing into the boundary tiles (PROBE), not by reading the image.
- **A NO SOLUTION result usually means the model forbids something the game allows.** Relax one flag (`warp_stand`, `edges:[]`, `floor`), or test it with one press.
- **"Nothing changed" must be proven by code,** either a GRID diff or the position in `objects`.
- **Exiting a floor resets the boulders.** Test everything in place first.

## Knowledge management

Write memory only in calm turns, one entry per turn. Store these next:
1. "verified: VR1F switch (17,13) pressed by boulder; ELEV edges still blocked; REACH no-edges reaches (1,1)".
2. `vr1f_probes_tested`: the list of `(stand, button)` pairs tested and their results.
3. The VR1F solution once it works.

*This block is updated over time by the evolution loop.*
