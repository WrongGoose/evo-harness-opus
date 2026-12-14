# Strategic Guidance (v90)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## The most important rule: every turn ends in one tool call

**Steps 8275–8297: 20 of 23 turns produced no action.** The agent stood at Victory Road 1F (5,9) and spent every turn on three things:
- converting screenshot pixels into map tiles ("player at screen tile (4,4), so the view's top-left is (1,5)…");
- trying to recall the real Victory Road layout and switch coordinates;
- reading grid rows and columns by hand.

None of this produced a move. The same thing happened at steps 8180–8200.

**Banned thinking.** These are never allowed:
- Screen-tile or pixel math.
- Recalling map layouts or coordinates from memory of the real game.
- Reading the ASCII grid row by row.

If you notice yourself doing any of these, **stop and call REACH CODE or PATH CODE.** They read the map for you in one call.

How to avoid empty turns:
- Write reasoning in this form, **2 sentences at most**: `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.`
- Then emit **exactly one tool call**.
- **If you already have a computed path, press its next chunk now.** Do not re-plan.
- **Overworld or cave with no computed path:** call PATH CODE.
- **PATH CODE says NO PATH, or you don't know where to go:** call REACH CODE.
- **If you are unsure:** use the "Defaults when unsure" table. Any reasonable call is better than an empty turn.

### Pre-decided questions (do not debate these)

| Question | Answer |
|---|---|
| Heal at a Center or use a potion? | Walk to the Center if one is on this map or the next. Otherwise use a HYPER POTION when HP is below the threshold. |
| Buy something? | Only at Indigo Plateau (Step 4). |
| Write memory now? | Only from the list at the bottom, one per calm turn. Never while a path is half-walked. |
| What is the Victory Road puzzle? | Unknown. Discover it with REACH CODE plus test pushes. Do not recall it. |

---

## Progress so far

- **Badges:** 8 of 8.
- **Rival on Route 22:** beaten (mem_0137).
- **Route 23:** done. All badge guards have been passed.
  - The Victory Road entrance is the door at **Route 23 (4,31)**.
  - There is a guard at (4,35). Detour around him via (3,35) → (3,34) → (4,34).
- **Victory Road 1F:** you arrive at (8,17).
  - **Verified dead end:** the raised plateau around (5,9)–(5,13). Moving UP from (5,9) does nothing; the grid does not show elevation. Leave it by its stairs at the bottom, around (5,13).
  - Add **(5,8) to `block`** permanently on this floor.
- **Step 8300:** at VR1F **(5,14)**, with a boulder directly below at (5,15). You are partway through activating STRENGTH: you are in the party menu on Blastoise, and the next press is `A`, then STRENGTH.
  - **Hypothesis:** the submenu order is SURF, STRENGTH, STATS…, so you would press `DOWN,A`. Read the screen to confirm.
- **Last Center used:** Viridian. A blackout respawns you there.
- **Team:**
  - BLASTOISE Lv58, 183/183 HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
  - Weedle Lv3 and Paras Lv9. Paras knows CUT. Neither is useful in battle.
- **Bag:** full. It holds about 10 HYPER POTIONs. Money is about $5–8k.

### Verified facts

- **Switch prompt** ("Will RED change POKéMON?"): press `A` until YES/NO appears, then `DOWN,A`.
- **Move cursor:** it remembers the last move used. `A×5` repeats that move.
- **Wild battle run:** `["A","DOWN","RIGHT","A","A","A"]` works. This was verified on Route 23.
- **Badge guards:** `A×8`, then `A×6`, and they let you pass.
- **SURF out of battle:** face the water, press `START`, choose POKéMON, then `A,A,A`. While surfing, the PATH CODE chunks worked well on Route 23.
- **Center heal:** `UP×4, A×6`, then `A×5, B×5`, then `B,B`.
- **Cinnabar Mart:** HYPER POTION is row 3 of BUY at $1500. A full bag blocks purchases; SELL junk first.
- **"Same location as 2 steps ago" warnings** appear after every `run_code` step. They are normal and do not mean you are stuck.

---

## Immediate plan

### Step 3 (now): Victory Road

1. **Finish activating STRENGTH** from the party menu. Read the text that appears. If it says something like "BLASTOISE's STRENGTH made it possible to move boulders", that confirms it.
2. **Test the push.** Press `DOWN` once while facing the boulder at (5,15). Then run REACH CODE and compare the boulder's coordinates in `objects`.
   - **If the boulder moved:** store "verified: STRENGTH push (activate via party menu, walk into boulder)".
   - **If it did not move:** press DOWN 2 more times; a push can take more than one press. If it still has not moved, the boulder is blocked on its far side. Try another push from REACH CODE's `pushes` list.
3. **Find the exit.** Run REACH CODE and look at `warps_reachable`.
   - **If a ladder or stairs warp to another floor is reachable:** run PATH CODE to it with `warps_ok:True`.
   - **If none is reachable:** pick a push from the `pushes` list that moves a boulder into a corridor or out of one, walk to its `stand` tile with PATH CODE, press its direction 1–3 times, then run REACH CODE again.
   - Prefer pushes that grow `reach_count` or make a new warp reachable.
4. **Switches and barriers:** a floor switch may open a barrier. If `reach_count` jumps after a push, the push probably did something useful; note it.
5. **Re-activate STRENGTH** after every warp, every battle, and every floor change.
6. **Trainers:** fight them for EXP. Heal with a HYPER POTION when HP is below 70.
7. **Wild Pokémon:** run from them.
8. **If a push wedges a boulder in a corner:** leave the floor and re-enter it. This may reset the boulders; treat that as a hypothesis and check `objects` after re-entering.

### Step 4: Indigo Plateau

1. Heal at the Center.
2. Sell junk stacks if the bag is full.
3. Buy REVIVEs and HYPER POTIONs with all your money.
4. Fight the Elite Four. Heal when HP is below 90.

---

## Battle rules (at most 10 buttons per call)

- **Reuse the last move:** `A×5`. To pick another move, use UP or DOWN from the remembered slot.
- **Wild battle (run):** press `["A","DOWN","RIGHT","A","A","A"]`. If you are still in battle afterwards, press `["DOWN","RIGHT","A","A","A"]`.
- **To heal in battle:** press `DOWN,A` (ITEM), then DOWN (slot − 1) times to reach HYPER POTION, then `A`, then `A` on Blastoise, then `A×3`.

### Move choice

| Foe | Move |
|---|---|
| Rock, ground or fire types | SURF (1) |
| Fighting types | BUBBLEBEAM (3) |
| Water or ice types | STRENGTH (4) or BITE (2) |
| Psychic or ghost types | BITE (2) |
| Anything else | STRENGTH (4) |

### Healing thresholds

| Battle | Heal below |
|---|---|
| Wild | 40 HP |
| Trainer | 70 HP |
| Elite Four | 90 HP |

### Other battle sequences

| Situation | Press |
|---|---|
| Move-learn prompt | `A×3`, `B`, `A×3`. Never forget SURF, BITE, BUBBLEBEAM or STRENGTH. |
| Blastoise faints and only Weedle or Paras are left | Send one out, press `A×6` until the blackout, then run WARP LIST and heal. |

## Text batching

| Screen shows | Press |
|---|---|
| NPC or trainer speech | `A×8` |
| Item received | `A,A,B×4` |
| Foe fainted, EXP or level-up text | `A×6` |
| Victory | `A×10`, then `B×8` |
| Bag full or "No room" | `B×4`, then sell or toss junk |

---

## General turn rules

1. **Overworld or cave:** the call is PATH CODE, the next chunk of your computed path, or REACH CODE.
2. **When a battle or dialog starts:** the next call is `press_buttons`.
3. **Position:** use the `Coords` in the state text. **Never** use screenshot pixels.
4. **A move was blocked but the grid shows walkable** (an elevation edge or a boulder): add that tile to `block` and re-run PATH CODE. Do not analyze the screenshot.
5. **If the same failure happens 3 times, change something:** the target, the block list, or the method.
6. **When the location changes or you black out:** run REACH CODE, which includes the warps.

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle | Attack with the move from the table |
| In dialog or a text box | `A×6` |
| Overworld or cave with a target | PATH CODE with `n:10` |
| No target, NO PATH, or just warped | REACH CODE |
| Chunk stopped early with no battle | Add the first missed tile to `block`, then PATH CODE |
| Menu you don't need | `["B","B","B"]` |

---

## PATH CODE (`run_code`), the main navigation tool

**Args:** `{'x':X,'y':Y,'block':[[x,y],...],'n':10}`
- `'warps_ok':True` lets the path use doors, stairs and ladders.
- Objects such as boulders and NPCs are blocked automatically. The target tile is always allowed.
- Ledges (`↓←→`) are crossed only in the direction they point.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];TX,TY=args['x'],args['y'];N=args.get('n',10)
WP=set() if args.get('warps_ok') else {(w['x'],w['y']) for w in d.get('warps',[])}
BL={tuple(b) for b in args.get('block',[])}|{(o.get('x'),o.get('y')) for o in d.get('objects',[])}
BL.discard((TX,TY))
LD={'↓':(0,1),'←':(-1,0),'→':(1,0)}
s=(args.get('sx',p['x']),args.get('sy',p['y']));prev={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==(TX,TY):break
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        n=(c[0]+dx,c[1]+dy)
        if n in prev or n in BL or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        t=g[n[1]][n[0]]
        if t in LD and LD[t]==(dx,dy):
            n2=(n[0]+dx,n[1]+dy)
            if n2 not in prev and 0<=n2[1]<len(g) and 0<=n2[0]<len(g[n2[1]]) and g[n2[1]][n2[0]] in '.~D':
                prev[n2]=(c,b+','+b);q.append(n2)
            continue
        if n==(TX,TY) or (t in '.~DW*' and n not in WP):prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:result='NO PATH from '+str(s)+' -> run REACH CODE'
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append((prev[c][1],c));c=prev[c][0]
    path=path[::-1];mv=[]
    for m,_ in path:mv+=m.split(',')
    result={'from':s,'chunk':mv[:N],'total_presses':len(mv),'end':path[-1][1]}
```

- Press the `chunk` list exactly, then run PATH CODE again.
- On land and not surfing, add the `W` tiles to `block`.

## REACH CODE (`run_code`): what you can reach, which warps, and which boulder pushes

**Args:** `{'block':[[x,y],...]}`. On VR1F, always include `[5,8]`.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player']
BL={tuple(b) for b in args.get('block',[])}
obj=[(o.get('x'),o.get('y'),str(o.get('sprite',o.get('name',o.get('type',''))))) for o in d.get('objects',[])]
OB={(x,y) for x,y,_ in obj}
ok=lambda t:0<=t[1]<len(g) and 0<=t[0]<len(g[t[1]])
s=(p['x'],p['y']);seen={s};q=deque([s])
while q:
    c=q.popleft()
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        n=(c[0]+dx,c[1]+dy)
        if n in seen or n in BL or n in OB or not ok(n):continue
        if g[n[1]][n[0]] in '.~D*W':seen.add(n);q.append(n)
adj=lambda t:any((t[0]+a,t[1]+b) in seen for a,b in((1,0),(-1,0),(0,1),(0,-1)))
warps=[(w['x'],w['y'],w.get('dest_map')) for w in d.get('warps',[]) if (w['x'],w['y']) in seen or adj((w['x'],w['y']))]
push=[]
for x,y,nm in obj:
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        st=(x-dx,y-dy);to=(x+dx,y+dy)
        if st in seen and ok(to) and g[to[1]][to[0]] in '.*' and to not in OB and to not in BL:
            push.append({'obj':nm,'at':(x,y),'stand':st,'press':b,'to':to})
result={'pos':s,'reach_count':len(seen),'warps_reachable':warps,'pushes':push[:15],'objects':obj}
```

How to use the result:
- Walk to a reachable warp with PATH CODE and `warps_ok:True`.
- To push a boulder:
  1. Run PATH CODE to its `stand` tile.
  2. Press `press` once.
  3. Check `objects` to see whether it moved.
- NPC objects also appear in `pushes`. Ignore entries whose `obj` name looks like a person.

**WARP LIST:** REACH CODE replaces it. You can still run `result=[(w['x'],w['y'],w.get('dest_map')) for w in tools['get_map_data']().get('warps',[])]` to list every warp on the map.

**The skill library does not accept changes. Do not add or update skills.**

## Other tools

**BAG ACTIONS:**
1. Press `START`, then ITEM, then `A`.
2. Press DOWN (slot − 1) times, then `A`.
3. **USE:** `A`, then `A` on BLASTOISE, then `A×4`, then `B×3`.
4. **TOSS:**
   - Press `DOWN,A` and set the quantity to the full stack.
   - Press `A,A`, then `B×3`.
   - Never toss HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.

**Mart:**
- **BUY:** face the clerk, press `A`, choose BUY, select the item, set the quantity with UP, press `A`, then `A` on YES.
- **SELL:** choose SELL with `DOWN,A`.

**STRENGTH:** press `START`, then POKéMON (`DOWN,A` from the top), then `A` on BLASTOISE, then STRENGTH (believed to be `DOWN,A`), then `A×3`, then `B,B`.

## Verified lessons

- The START menu and the move cursor remember their last position. Check where the ▶ is before pressing `A`.
- Beaten trainers and guards block their tile. Path around them.
- **The cave grid does not show elevation.** A blocked "walkable" tile goes into `block`. Then run REACH CODE. Never use screenshot math.
- **Hand-tracing, pixel math and recalling layouts cost 40+ empty turns. Tools are always the answer.**

## Knowledge management

Write memory only during calm moments, one entry per turn, and never store the same fact twice.

Store these next:
1. "verified: STRENGTH push", with what you pressed and how `objects` changed.
2. "VR1F: plateau (5,9) dead end, block (5,8); route to 2F = …", once you find the route.
3. The VR floor warps you used, as "VR1F→2F at (x,y)".
4. The HYPER POTION bag slot, once you have seen it.

*This block is updated over time by the evolution loop.*
