# Strategic Guidance (v96)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## ⛔ Rule 0: emit the call first, think second

**The record so far:**
- In steps 8651–8700, **about 22 of 50 turns emitted no call.** Those turns logged `tool_calls`, `ResponseAdapter`, or reasoning that was cut off.
- The two long streaks (8651–8659 and 8669–8678) both began when the ▶ step **did not match the state**:
  - In one, the boulder was "on the switch" and nothing had opened.
  - In the other, the boulders had reset and the warp-stand test assumed a boulder at (9,16).
- The agent then fell back on pixel math and "real Red VR1F layout" recall. **None of that produced a single fact.**

**Where facts came from.** Every fact in this window came from a pressed button or a code result:
- The warp-stand test at 8673–8674.
- The SOKOBAN 18-push plan at 8676.
- Ten verified pushes.

**Format, enforced. The reasoning has at most 2 sentences:**
`ANALYZE: <pos, boulder positions, HP>. PLAN: <call> → expect <change>.` Then emit the call.

**Rules for when to stop thinking and act:**
- **If you have already named a call,** emit it. Do not re-analyze.
- **If the previous turn emitted no call,** emit the current ▶ step verbatim.
- **If the ▶ step does not match the state,** run SOKOBAN `{'edges':ELEV,'bgoal':[17,13],'warp_stand':True}`. It is always a valid call.
- **Stop words.** If you catch yourself writing any of these, stop and emit the ▶ step or SOKOBAN:
  - "row", "column x=", "pixel", "screen tile"
  - "real map", "real layout", "I recall"
  - "in Red the switch", "how the switch works"
- **After 2 `run_code` calls in a row,** the next call must be `press_buttons`.
- **Doubt about game mechanics is settled by one button press or one code call.** It is never settled by recall.

---

## ▶ NEXT ACTION

**State at step 8700:**
- VR1F, player at (8,14), HP 183/183, STRENGTH active.
- **Boulder A** started at the entrance (5,15). Its verified route so far:
  - DOWN to (5,16).
  - RIGHT ×4 to (9,16).
  - UP ×2, pushed from (9,17), to (9,14).
  - RIGHT to **(10,14)**.
- **Boulder A is partway through the 18-push SOKOBAN plan to the switch at (17,13).**
- The other boulders are at (14,2) and (2,10).
- The planned next presses are RIGHT to (9,14), then push RIGHT ×3 to get the boulder to (13,14).

**Do these in order, one per turn:**

0. **Guide check.** If `read_guide` has not been called since step 8700, call it once now.
   - Reasoning to give: "stuck on VR1F for 700+ steps; boulder switch (17,13) placement didn't visibly open anything; ladder (1,1) unreachable".
   - If it opens, follow it, and it overrides the steps below.
   - If it is still closed, note the step count it gives and continue.
1. **Finish pushing boulder A onto (17,13).**
   - If the remaining plan is not in RESULTS, re-run SOKOBAN `{'edges':ELEV,'bgoal':[17,13],'warp_stand':True}`. This worked at 8699.
   - After every push or battle, check that `objects` shows the boulder where you expect it.
2. **Snapshot before the final push.** When the boulder is one push away from (17,13), run GRID CODE with no `base`. Keep the `grid` it returns.
3. **Push onto (17,13).**
   - Press `A×3` to clear any dialog or sound text.
   - Then confirm that `objects` shows a boulder at **(17,13)**.
   - The earlier claim that "the boulder was on (17,13) and nothing opened" was **never confirmed in `objects`**. Treat it as unverified.
4. **Diff.** Run GRID CODE with `{'base': <grid from step 2>}`.
   - Ignore the `I`/`N` tiles that moved with you and the boulder.
   - Any other changed tile marks the opened barrier.
   - Run PATH to it, or REACH `{'edges':ELEV}` and check `(1,1)_reached`.
5. **If nothing changed, run these physical tests, one per turn:**
   1. REACH `{'edges':[]}`. If `(1,1)_reached` is True, the ELEV edges are the only obstruction.
      - Walk to (7,9) and press `UP` once.
      - Then try the same from (6,9) and (5,9).
      - Any one that succeeds means that edge was the barrier. Delete it from ELEV.
   2. DIAG `{'edges':ELEV,'goal':[1,1],'warp_stand':True}`. Then walk to the `near_goal` tiles and press toward (1,1) once each.
   3. SOKOBAN `{'x':1,'y':1,'edges':ELEV,'warp_stand':True}` with the switch boulder left in place.
6. **⛔ Do NOT exit VR1F while a boulder sits on (17,13)** unless you are deliberately testing persistence. At 8661, leaving reset every boulder and threw away all that work.
   - **A persistence test** is only allowed after steps 4–5 fail. It goes:
     1. Exit.
     2. Re-enter.
     3. Run REACH `{'edges':[]}` and GRID diff against the step-2 snapshot.

**If boulders are wedged and no plan exists:**
1. Exit with DOWN from (8,17) or (9,17).
2. Press `UP` to re-enter.
3. Re-activate STRENGTH.
4. Re-run SOKOBAN.

---

## Progress so far

- **Badges:** 8 of 8.
- **Rival:** beaten.
- **Victory Road entrance:** Route 23 (4,31).
  - Exiting VR1F puts you at Route 23 (4,32).
  - Pressing `UP` from there re-enters at VR1F (8,17).
- **VR1F goal:** the ladder at **(1,1)**.

### VR1F verified facts

- **Edge list.** Each entry is a move forbidden in both directions:
  ```
  ELEV = [[5,9,5,8],[6,9,6,8],[7,9,7,8]]
  ```
  - These edges could be the barrier that the switch opens. Re-test them after the switch.
- **Warp tiles (8,17) and (9,17):** you can stand on both and stay on VR1F (verified at 8674).
  - Exiting needs a further DOWN press.
  - The player may stand on them; boulders may not.
- **Pushes verified with boulder A, starting from the entrance (5,15):**

  | From | Push | To |
  |---|---|---|
  | (5,15) | DOWN | (5,16) |
  | (5,16) | RIGHT ×4 | (9,16) |
  | (9,16) | UP, standing at (9,17) | (9,15) |
  | (9,15) | UP | (9,14) |
  | (9,14) | RIGHT, standing at (8,14) | (10,14) |

  - (10,16) is a wall.
- **Column 5 is open:** you can walk from (5,10) to (5,14).
- **Reset:** exiting and re-entering resets all boulders (verified twice).
- **Wedge:** pushing (2,10) UP onto (2,9) wedges it.
- **Reach count from the entrance area** is about 69–71 tiles.
- **Learning edges:** whenever a move fails on a walkable-looking tile with no battle or dialog, append `[from_x,from_y,to_x,to_y]` to ELEV.
- **Wild encounters:** about one every 8 steps.
  - Run from them.
  - Afterwards, check the boulder position in `objects` and continue. Never re-press an old chunk.

---

## Verified facts (general)

- **Activating STRENGTH:**
  1. Press `START`, then `DOWN,A` from POKéDEX to open POKéMON. Check ▶ first.
  2. Press `A` on BLASTOISE (the top slot).
  3. Press `DOWN,A` to choose STRENGTH (SURF is listed first).
  4. Press `A`, then `B,B`.
  - STRENGTH wears off on a map change.
- **STRENGTH push:** walk into the boulder. One press moves it one tile.
- **Wild battle run:** press `["A","DOWN","RIGHT","A"]`, then `A` on "Got away safely".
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
   - If the floor has a switch, use the snapshot → push → diff routine from ▶ steps 2–4.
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
| On VR1F with no plan, or the ▶ step does not fit | SOKOBAN `bgoal:[17,13]` |
| Unsure whether a move or barrier works | Press that one direction once and read the coords |
| Unneeded menu | `["B","B","B"]` |

---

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
- `{'edges':[]}` tests whether the edges are the only obstruction.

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
- `warp_stand` lets the **player** stand on warp tiles (verified safe on (8,17) and (9,17)). Boulders still never go onto warps.
- Optional `'floor'` extends the set of characters a boulder or player may stand on.
- If you lose the plan mid-execution, just re-run it from the current state. It is cheap.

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

**Executing a plan:** you may combine a short walk and its push into one press call. This worked well in 8690–8700.
1. Walk to `stand`. Use PATH with `'edges':ELEV`, plus `'warps_ok':True` if `stand` is a warp tile.
2. Press `press` once.
3. Check `objects` to confirm the boulder is at `to`.
4. If it did not move, re-activate STRENGTH and retry once. If it still fails, add the edge `[b,to]` and re-run SOKOBAN.
5. After a wild battle, read the boulder position from `objects` and continue from there.
6. If anything is wedged, reset by exiting and re-entering, then re-run SOKOBAN.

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

- **Physical tests produce facts; hand-tracing and recall produce nothing.**
  - The warp-stand test took 1 press.
  - Ten pushes took about 12 calls.
  - About 20 recall and pixel turns produced zero facts.
- **A NO SOLUTION result usually means the model forbids something the game allows.** Examples are warp tiles, edges, or unusual floor characters. Relax one assumption with a flag (`warp_stand`, `edges:[]`, `floor`), or test it with a single press.
  - `warp_stand:True` turned NO SOLUTION into an 18-push plan.
- **"Nothing changed" must be proven by a code check,** either a GRID diff or the boulder position in `objects`. Do not judge it from the screenshot.
- **Never leave a floor right after solving a puzzle on it.** Exiting resets the boulders. Test everything in place first.
- Cave elevation goes into the model as edges, never as blocked tiles. Learned edges may hide a switch barrier, so re-test them after any switch.

## Knowledge management

Write memory only in calm turns, one entry per turn. Store these next:
1. "verified: VR1F warp tiles (8,17),(9,17) standable; DOWN exits".
2. "verified: VR1F boulder route (5,15)→D(5,16)→R×4(9,16)→U×2 from (9,17)→(9,14)→R(10,14); SOKOBAN warp_stand bgoal (17,13) = 18 pushes".
3. The result of the switch: the GRID diff, the REACH results, and the edge re-tests.
4. The VR1F solution once it works.

*This block is updated over time by the evolution loop.*
