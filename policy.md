# Strategic Guidance (v102)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## ⛔ Rule 0: emit the call. Keep reasoning to one line.

**The record so far:**

| Steps | Turns with no call |
|---|---|
| 8751–8800 | 44 of 50 |
| 9051–9100 | about 25 of 50 |
| 9151–9200 | about 14 of 50 |
| 9251–9300 | **4 of 50 (9257, 9267, 9281, 9282). Keep this up.** |

**The format is working.** Most turns in 9251–9300 were `CALL: … EXPECT: …` and moved the game forward.

**The remaining dead turns** were:
- Broken "ResponseAdapter" output at 9267, 9281 and 9282.
- Multi-sentence route essays at 9257, 9263 and 9276.

**Hard format.** Your reasoning is **one line, under 30 words**:
`CALL: <tool + args>. EXPECT: <what changes>.`
- Write nothing else, then emit the call.

**Banned in your thinking. If you notice one, stop and emit the default call:**
- pixels, "screen coordinates", "stale", "another floor"
- "raised platform", "cliff", "enclosed", "platform boundary", "row N has…"
- "real game", "I recall", "recalling", "tracing back", "going back over", "I'm checking…", "I'm wondering…", "that doesn't quite square"
- Re-debating anything listed under **Verified**.

**Ignore the "Movement attempted but coordinates unchanged" warning** while in battle, dialog or menus. It is noise there.

**Default calls when unsure:**
- **Stuck on a tile, or PATH failed twice from the same tile:** run the ESCAPE TEST.
- **On a VR floor and unsure:** run REACH with that floor's edges.
- **If the previous turn emitted no call:** this turn's call is the next unchecked ▶ item, copied verbatim.
- **After 2 `run_code` calls in a row:** the next call is `press_buttons`.
- **Never read the same memory entry twice within 30 steps.**

---

## ⏱ Step sinks found in 9251–9300 (fix these)

**1. Wild battles took 3 calls each** (9254–56, 9260–62, 9278–80). Use **one call**:
- `["B","B","DOWN","RIGHT","A","B","B"]`
- This presses B to clear the "appeared" text, selects RUN, then uses B to clear "Got away safely".
- B does not interact with tiles, so it is safe in the overworld.
- **Test this once.** If the coords show the overworld afterward, store "verified: one-call run". If a failed escape leaves you in battle, send the same call again.

**2. Healing took 11 calls (9265–9275), and it used a plain POTION, not a HYPER POTION.**
- The fix is to stop scrolling blind. Run `run_code` once to print the bag list from `state_text`: `print([l for l in tools['get_game_state']()['state_text'].split('\n') if 'POTION' in l.upper() or 'ANTIDOTE' in l.upper() or 'HEAL' in l.upper()])`.
- If the state text has no bag list, open the bag and read it once.
- Store the slot numbers in memory entry `bag_slots`, for example "HYPER POTION=slot N, ANTIDOTE=slot M".
- Then heal in **one or two calls**: `START`, `DOWN` (to ITEM), `A`, `DOWN×(N−1)`, `A,A,A`, `A×3`, `B×4`.
- Slots shift when an item runs out or is tossed. Re-check them only if the expected HP change does not happen.

**3. Poison drains HP every step and adds a text box every battle turn.**
- Cure it with ANTIDOTE or FULL HEAL if you have one, the same way as a potion.
- If you have neither, use HYPER POTIONs and keep moving.
- Poison clears at the Indigo Plateau Center.

**4. Trainer battles took one call per tiny action.** The move cursor **remembers your last move** (seen at 9298–9300). For each attack turn, use **one call**:
- `["B","B","A","A"]`: B clears the text, A opens FIGHT, A uses the remembered move.
- If you need a different move, use `["B","B","A","UP","UP","UP","DOWN×(slot−1)","A"]`. In practice that means pressing UP×3 to reach slot 1, then DOWN as needed.

---

## ▶ NEXT ACTION (at step 9300: VR3F (17,3), in a trainer battle vs Dewgong at low HP)

**Map of known links (verified by warping):**
- VR1F ladder (1,1) leads to VR2F (0,8).
- VR2F (23,7) ↔ VR3F (23,7).
- The VR2F ladder at (25,14) leads to VR3F (27,15). The 2F side has not been reached.
- VR2F (27,7) ↔ VR3F (26,8). Neither side has been reached.
- The VR2F **exit** is believed to be at (29,7)/(29,8). It has not been reached.
- **Guide summary** (stored in `vr2f_guide`): a VR3F boulder must be pushed into a **hole** so that it drops onto a 2F switch.

**Verified on VR3F at 9276–9285:** the east route along row 2 works: (9,2) → (14,2) → (17,3). The current PATH target is (23,10), next to the **boulder at (24,10)**.

**Edges per floor.** Pass the list for the **current** floor only.
- **VR2F EDGES:** `[[22,14,23,14],[21,12,21,11],[22,14,22,13],[21,12,22,12],[25,11,25,12]]`
- **VR3F EDGES:** `[[9,2,8,2],[9,2,9,1],[10,2,10,1],[11,2,11,1],[12,2,12,1]]`

**Do these in order, one call per turn:**

1. **Finish the battle.** Use `["B","B","A","A"]` each turn until it is won, then `A×10`, `B×8`.
2. **If Blastoise is under 100 HP or poisoned:**
   - Get the slots from `bag_slots`. If that entry does not exist, use the one-call print above, then store it.
   - Use a HYPER POTION, and an ANTIDOTE or FULL HEAL if you have one.
3. **Call `process_memory` `update` on `vr2f_facts`.** Store:
   - both edge lists;
   - the link list;
   - "VR3F row 2 east route (9,2)→(14,2)→(17,3) works";
   - "boulder at VR3F (24,10)".
4. **PATH** `{'x':23,'y':10,'edges':VR3F_EDGES}` and press the chunks.
5. **At (23,10):**
   - Run REACH with VR3F_EDGES.
   - Make one `SEE:` line naming any hole (a dark round pit) and its approximate tile.
6. **Run SOKOBAN** `{'bgoal':[HX,HY],'bwarp':True,'edges':VR3F_EDGES,'max':4000}`.
   - If the hole tile is unknown, run SOKOBAN `{'x':27,'y':15,'warp_stand':True,'max':4000}`.
   - If that fails, run it with `{'x':26,'y':8,...}`.
7. **Execute the plan.**
   - After the boulder falls, diff `objects` and `warps`.
   - Go back to VR2F through (23,7). Run REACH with VR2F_EDGES and take any newly reached warp: (25,14), (27,7) or (29,x).
8. **If steps 4–7 fail:** run PROBE on VR3F and test at most 4 probes.

---

## ESCAPE TEST (use when stuck on a tile)

1. Press `["DOWN","DOWN"]`, then check the coords.
2. If you did not move, press `["LEFT","LEFT"]`, then `["RIGHT","RIGHT"]`, then `["UP","UP"]`, one direction per call.
3. Each direction that fails becomes an edge in the current floor's list, stored that turn.
4. Each direction that works means you should run REACH from the new tile.

**Never** reason about the terrain instead of pressing.

## Procedure for testing a probe

A probe is `(stand, button, target, char)`.

1. Walk to `stand`.
2. Press `button` twice. The first press may only turn you.
3. **If you moved to a tile outside R,** you found a link. Store it, then run REACH.
4. **If the target is a boulder,** check whether it moved in `objects`. If it did, run REACH.
5. **If you did not move,** add an edge, store it, and go to the next probe.

**Wild battles** stop your presses early. That is **not** a failed move. Run away with the one-call run, then re-run PATH from your current coords.

---

## Progress so far

- **Badges:** 8 of 8. Rival beaten.
- **VR1F** is solved.
- **VR2F:** the SW boulder was put on the switch at (1,16) by pushing the (4,14) boulder R, L, D, L.
  - Exiting the floor resets the boulders.
  - Pushing the (5,5) boulder UP twice wedges it.
- **Now:** on VR3F, heading for the boulder at (24,10) and the hole, to open the VR2F east section.

**Rules for every Victory Road floor:**
1. After a map change, re-activate STRENGTH before pushing.
2. Run REACH and take any new reachable warp.
3. Make one `SEE:` line for switches and holes.
4. Run SOKOBAN with `max` ≤ 4000, then run PROBE.
5. Never repeat a push sequence that wedged.
6. After a switch or a fall, diff `objects` and `warps`.
7. Fight trainers. Run from wild Pokémon in one call.

**Indigo Plateau:**
1. Heal at the Center. This also cures poison.
2. Sell junk.
3. Buy REVIVEs and HYPER POTIONs.
4. Fight the Elite Four. Heal below 90 HP.

---

## Verified facts (general)

- **Activating STRENGTH:** `START`, then `DOWN,A`, then `A` on BLASTOISE, then `A,DOWN,A`, then `A,B,B`.
  - Check the cursor (▶) first.
  - It lasts until a map change.
- **STRENGTH push:** walk into a boulder **listed in `objects`**. One press moves it one tile. Confirm the result in `objects`.
- **Boulders:**
  - Cannot enter ordinary warps or `?` tiles.
  - Holes are the goal, so use `bwarp:True`.
  - Pushing UP into a dead end wedges it.
- **Switches and holes** are visible on screen only.
- **Screen rocks absent from `objects`** are walls.
- **Exit/re-enter resets the boulders on that floor.**
- **The battle move cursor remembers the last move used.**
- **Center heal:** `UP×4, A×6`, then `A×5, B×5`.
- **Tool results appear only once.** Copy anything you need to memory that turn.
- **SOKOBAN:** always pass `'max':4000` or less.

**Team:**
- BLASTOISE Lv58, about 186 HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
- Weedle and Paras (CUT).

**Status at 9300:** Blastoise was poisoned with about 91–111 HP. **Bag:** full, about 10 HYPER POTIONs. Slots are unrecorded, so record them in `bag_slots`.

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
| Wild battle | `["B","B","DOWN","RIGHT","A","B","B"]` |
| Heal in battle | `DOWN,A`, then DOWN×(slot−1), then `A`, `A` on Blastoise, `A×3` |
| "Will you switch?" | `B` |
| Move-learn prompt | `A×3`, `B`, `A×3`. Never forget a current move. |
| Speech | `A×8` |
| Item received | `A,A,B×4` |
| Faint, EXP or level-up text | `A×6` |
| Victory | `A×10`, then `B×8` |

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle | Use the tables above |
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
2. If a battle interrupted you, run away and re-run PATH. That is not a failure.
3. If you stopped early with no battle, add the failed move as an edge and re-run PATH.
4. If PATH fails twice from the same tile, run the ESCAPE TEST.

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
- `{'bgoal':[X,Y],'bwarp':True,...}` pushes a boulder onto (X,Y), such as a switch or a hole.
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
- **TIMEOUT:** add `block` tiles to cut off far areas, or target the nearest boulder. Never just raise `max`.
- **NO SOLUTION:** relax one flag (`bwarp`, `floor`), or test with a single push.

**Executing a plan:**
1. Walk to `stand` and press `press`.
2. Confirm in `objects` that the boulder is at `to`.
3. If it did not move, press once more.
4. If it still has not moved, add `to` to `bblock` and re-run SOKOBAN.

**The skill library does not accept changes. Do not add or update skills.**

## Other tools

**BAG ACTIONS** (use the slot numbers stored in `bag_slots`):
1. `START`, then ITEM, then `A`.
2. DOWN×(slot−1), then `A`.
3. **USE:** `A`, then `A` on BLASTOISE, then `A×4`, then `B×3`.
4. **TOSS:** `DOWN,A`, set the quantity, `A,A`, then `B×3`.
   - Never toss HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.

**Mart:**
- **BUY:** `A` on the clerk, then BUY, pick the item, set the quantity with UP, then `A,A`.
- **SELL:** `DOWN,A`.

## Verified lessons

- **A press beats a theory.** One `DOWN` at 9171, and the plain PATH re-runs at 9276–9284, got further than any terrain essay.
- **Re-running PATH after a battle works.** That is how the agent went (9,8) → (17,3) on VR3F in 9251–9285.
- **Batch the routine sequences.** Runs, attacks and heals should each be one or two calls. Scrolling the bag blind cost 11 steps and used the wrong potion.
- **Keep edges separate per floor**, and add each failed move to the current floor's list immediately.
- **Big SOKOBAN searches time out.** Cap them at 4000 states and narrow the board with `block`.
- **A failed push says nothing about STRENGTH.** Re-activate it only after a map change.

*This block is updated over time by the evolution loop.*
