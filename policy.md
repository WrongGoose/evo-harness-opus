# Strategic Guidance (v72)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (6):** Boulder, Cascade, Thunder, Rainbow, Soul, **Marsh** (Sabrina beaten, about step 6468).
  - Still missing: Volcano (Cinnabar) and Earth (Viridian).
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone.
  - SURF, STRENGTH, CARD KEY.
  - Silph Co. (Giovanni beaten, MASTER BALL received), Saffron Gym.
- **Now (step 6500):**
  - You are in the **Route6Gate** at (3,0), heading south toward Vermilion.
  - HP is full (167/167). You healed at the Saffron Center and paralysis is cured.
- **Team:**
  - BLASTOISE, about Lv50. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4). Keep these moves.
  - Paras knows CUT.
- **Key items:** CARD KEY, S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, HELIX FOSSIL, TOWN MAP, RARE CANDY, MASTER BALL, TMs (including Sabrina's TM).

---

## Immediate plan (one call per turn)

1. **Route6Gate → Route 6 → Vermilion.**
   - Press `DOWN×6` to leave the gate.
   - On Route 6, run WARP LIST or `nav_to` toward the bottom edge, then press DOWN at the edge.
   - Expected result: the location becomes VermilionCity.
2. **Vermilion → Route 11 (east edge).**
   - On Route 11, run WARP LIST and look for a `dest_map` containing DIGLETT.
   - Store that coordinate immediately.
3. **Diglett's Cave.**
   - Use WARP LIST each floor and `nav_to` to the warp whose `dest_map` is not ROUTE_11.
   - Hypothesis: it exits onto Route 2. Then go south to Viridian, then Pallet.
4. **Pallet → Route 21 (south edge).**
   - Use SURF from the shore. Surf south to Cinnabar.
5. **Cinnabar.**
   - Hypothesis: the Gym is locked and the SECRET KEY is in the Pokémon Mansion.
   - Store each Cinnabar warp the moment you see it.
   - Heal at the Cinnabar Center (find it with WARP LIST) before the gym.
6. **Fallback (test only if step 3 fails, e.g. no Diglett warp is found):**
   - Go to Fuchsia, then surf west along Routes 19/20 toward Cinnabar.
7. **Viridian Gym last.** Test whether it opens once you have 7 badges.

**WARP LIST (`run_code`):**
```python
d=tools['get_map_data']()
result=[(i+1,w['x'],w['y'],w.get('dest_map')) for i,w in enumerate(d.get('warps',[]))]
```

---

## Empty-turn rule (still the #1 risk)

**What went wrong (steps 6451–6500):**
- There were 6 empty turns: 6459, 6475, 6476, 6477, 6485 and 6494.
- Every one came after long thinking: tracing warp indices, room layouts, or comparing routes.
- At step 6478, a single `run_code` BFS over pads solved in one call what 3 turns of thinking could not.

**Hard rules:**
1. **Reasoning has at most 2 sentences and no more than 2 coordinate pairs.** If you start counting indices, tracing rows, or comparing routes, stop and call `run_code` (WARP LIST, PAD GRAPH, GATE+WARP SCAN or PATH CODE), or follow the Immediate plan as written.
2. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make the call and write nothing after it.
3. **If the previous step was empty, this turn is one call from the defaults table, with at most 15 words of reasoning.**
4. **When `nav_to` returns `no path` in a gym or building with pads, the very next call is PAD GRAPH.** In an ordinary map with no pads, the next call is GATE+WARP SCAN.
5. **Route choice is already decided** in the Immediate plan. Do not re-deliberate it.

## Defaults when unsure

| Situation | Default action |
|---|---|
| Dialog or repeat text | `["B","B"]` |
| Trainer or battle text | `["A","A","A"]` |
| "Will you change Pokémon?" / "about to use" / YES/NO box | `["B"]` |
| Menu or bag you don't need | `["B","B","B"]` |
| Overworld, target known | `run_skill nav_to` |
| Overworld, target unknown | `run_code` WARP LIST |
| `nav_to` says no path, map has pads | `run_code` PAD GRAPH |
| `nav_to` says no path or stuck, no pads | `run_code` GATE+WARP SCAN |
| At a map edge and the map didn't change | Shift one tile sideways, then press the edge direction ×2 |

---

## Verified lessons

**Warp ids:**
- A `dest_warp_id` N means warp list entry **N-1** (it is 1-based). Verified in the Saffron Gym.
- In a pad maze, the destination is a pad on the same map. Step off it and onto the next pad.

**Pad chains:**
- `nav_to` onto a pad returns `no path from (x,y)`. The (x,y) is where you landed, so it is not a failure.
- Continue the chain from that position.

**Map edges and doors:**
- At the Saffron south exit (21,35), pressing DOWN was blocked. `LEFT, DOWN×2` worked and led to Route 6 (10,1).
- The Route 6 gate door was entered by pressing DOWN at (10,1).
- At edges and doors, shifting one tile sideways is the fix.

**Gates:**
- `G` tiles are walls to BFS.
- Fix: stand next to the gate, face it, and press `A`. This text appears: "Bingo! CARD KEY". Then run `nav_to` again.

**Trainers:**
- A `stuck` result can mean a trainer spotted you. Check the dialog and battle.
- Beaten trainers block their tile forever. Treat them as walls.

**PAD GRAPH (`run_code`):** finds the chain of pads to a target tile. Pass `args={'x':X,'y':Y}`.
```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];W=d.get('warps',[]);T=(args['x'],args['y'])
def region(s):
    seen={s};q=deque([s])
    while q:
        c=q.popleft()
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            n=(c[0]+dx,c[1]+dy)
            if n in seen or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
            if g[n[1]][n[0]] in '.~DI' or any((w['x'],w['y'])==n for w in W):seen.add(n);q.append(n)
    return seen
s=(p['x'],p['y']);prev={s:None};q=deque([s]);hit=None
while q:
    c=q.popleft();R=region(c)
    if T in R:hit=c;break
    for w in W:
        if (w['x'],w['y']) in R and w.get('dest_warp_id') and str(w.get('dest_map','')).upper().replace('_','') in d['location'].upper().replace('_',''):
            i=int(w['dest_warp_id'])-1
            if 0<=i<len(W):
                n=(W[i]['x'],W[i]['y'])
                if n not in prev:prev[n]=(c,(w['x'],w['y']));q.append(n)
if not hit:result='NO PAD ROUTE'
else:
    pads=[];c=hit
    while prev[c]:pads.append(prev[c][1]);c=prev[c][0]
    result={'pads_in_order':pads[::-1],'then_target':T}
```
- Then call `nav_to` on each pad in order, one call per pad.

**GATE+WARP SCAN (`run_code`):**
```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player']
s=(p['x'],p['y']);seen={s};q=deque([s])
while q:
    c=q.popleft()
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        n=(c[0]+dx,c[1]+dy)
        if n in seen or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        if g[n[1]][n[0]] in '.~D':seen.add(n);q.append(n)
gates=[]
for y,row in enumerate(g):
    for x,ch in enumerate(row):
        if ch=='G':
            for dx,dy,b in((1,0,'LEFT'),(-1,0,'RIGHT'),(0,1,'UP'),(0,-1,'DOWN')):
                a=(x+dx,y+dy)
                if a in seen:gates.append({'gate':(x,y),'stand':a,'face':b})
W=[w for w in d.get('warps',[]) if any((w['x']+dx,w['y']+dy) in seen for dx,dy in((0,0),(1,0),(-1,0),(0,1),(0,-1)))]
result={'reachable_gates':gates,'reachable_warps':W}
```

**Using the GATE+WARP SCAN result:**
1. Run `nav_to` to a `stand` tile.
2. Press `[face, "A"]`, then `["B","B"]`.
3. Run `nav_to` to your target again.
4. If there is no gate, run `nav_to` onto a reachable warp, then store its destination.

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run.** Press `A`, then `DOWN, RIGHT, A`, then `A`.

**Trainer move choice:**

| Foe | Move |
|---|---|
| Normal types and weak birds | BUBBLEBEAM (3) or STRENGTH (4) |
| Fire, rock or ground types (Cinnabar gym is likely fire) | SURF (1). Verified vs Giovanni. |
| Water/Flying foes | STRENGTH (4) |
| **Grass foes** | **STRENGTH (4)**, BITE (2) as the backup. Never use SURF or BUBBLEBEAM. |
| Psychic foes, strong foes, leaders | SURF (1). Verified vs Sabrina, including Alakazam. |

**Picking a move:**
- `A×4` reuses the remembered move. Verified through Giovanni's and Sabrina's whole teams.
- To change moves, press `A`, read the ▶ cursor, then UP/DOWN to the move and `A×4`, all in one call.

**Switch prompt after a foe faints (verified):**
- Press `A×6` for the EXP text.
- Then press `["B"]` per call, usually 2–3 calls ("about to use", then YES/NO), until the next foe appears.

**Move-learn prompt (verified):**
1. `["A","A","A"]` until the YES/NO box "Delete an older move?" appears.
2. `["B"]`, which answers "Abandon learning?" with YES highlighted.
3. `["A","A","A"]`.
- Never forget SURF, BITE, BUBBLEBEAM or STRENGTH.

**Bag rule:** never scroll the bag blind.
1. Run `run_code` to find the item's index in `state_text`.
2. Make one `press_buttons` call with the exact DOWN count.
3. Spend at most 2 calls in the bag per battle turn.

**Item use:**
- In battle: `DOWN, A`, then the counted DOWNs, then `A×3`.
- Out of battle: `START`, ITEM, the counted DOWNs, `A×4`, then `B×3`.

**Heal thresholds:**

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer | 70 |
| Gym leader or boss | Start above 125 |

- **Status cures:** PSN → ANTIDOTE, SLP → AWAKENING, PAR → PARLYZ HEAL.
  - Paralysis cost several turns vs Sabrina. If PAR before a boss, cure it or heal at a Center first.
- **If BLASTOISE faints and you black out:** note where you woke up, store it, and walk back.

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| Text after "received X" | `B×6` |
| Trainer or rival speech | `A×6` |
| Foe fainted / EXP text | `A×6` |
| Victory / prize / badge text | `A×10`, then `A×6,B×4` |
| Locked-door, gate or repeat text | `B×2` |

---

## Skills (verified)

**`nav_to` is the only working navigation skill.**

| Result | Meaning |
|---|---|
| `arrived` | It arrived. |
| `map changed to X` | You took a warp or pad. Store the link. |
| `no path from (x,y)` with a new position | You took a pad. Continue from there. |
| `no path` and the position is unchanged | Run PAD GRAPH or GATE+WARP SCAN. |

- `nav_to` onto a door tile sometimes stops one tile short, e.g. (10,30) instead of door (9,29). Then press the 1–2 remaining directions.
- **The skill library does not accept changes.** Do not add or update skills.
- Never recall game data from memory or "pokered". Use the state JSON, `run_code`, or walking.
- When `Context` is `dialogue` or `battle`, press buttons immediately.

**PATH CODE (`run_code`):**
- Pass `args={'x':X,'y':Y}`. Add `'warps_ok':True` to allow stepping onto pads.
- Next turn, press the first 6–8 buttons.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];TX,TY=args['x'],args['y']
WP=set() if args.get('warps_ok') else {(w['x'],w['y']) for w in d.get('warps',[])}
s=(p['x'],p['y']);prev={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==(TX,TY):break
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        n=(c[0]+dx,c[1]+dy)
        if n in prev or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        if n==(TX,TY) or (g[n[1]][n[0]] in '.~D' and n not in WP):prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:result='NO PATH'
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append(prev[c][1]);c=prev[c][0]
    result=path[::-1]
```

---

## Navigation reference

**Field moves:**
- SURF: `START` → POKéMON → BLASTOISE → `A,A` → `A`. Face the water first.
- STRENGTH: same menu path; choose STRENGTH, then walk into the boulder.
- CUT: face the tree, then `START` → POKéMON → PARAS → `A,A` → `A×3`.

**Pokémon Center:**
- Call 1: `UP×4, A×8`.
- Call 2: `A×5, B×5`.

| City | Center location |
|---|---|
| Lavender | (3,6) + UP |
| Celadon | (41,9) |
| Cerulean | (19,17) |
| Fuchsia | (19,28) + UP |
| Saffron | (9,29). nav_to lands at (10,30), then `LEFT, UP`. |
| Vermilion, Viridian, Cinnabar | Find it with WARP LIST, then store it. |

**Known routes:**
- Saffron south exit: (21,35), then `LEFT, DOWN×2` → Route 6 (10,1). Then DOWN into the gate door → Route6Gate (3,0). Then `DOWN×6`.
- Lavender → Celadon: Route 8 Underground (13,3) → Route 7 (5,14) → Route 7 (0,3) + LEFT.

## Knowledge management

- **Memory done:** mem_0030 (Silph, Giovanni) and saffron_gym_center (Saffron Center, Gym exit, Marsh Badge).
- On the next calm overworld turn, add one `process_memory` call with these entries:
  1. "verified: dest_warp_id is 1-based; Saffron Gym exit chain (1,3)→(15,5), (19,9)→(19,15), (19,17)→(11,15), exit door (9,17)."
  2. "verified: Saffron south exit needs LEFT then DOWN; Route 6 gate door is entered with DOWN at (10,1)."
  3. "verified: move-learn decline = A×3, B, A×3; process_skill add/update has no effect."
- After that, store every new town warp (Center, Gym, cave entrance) the moment you see it.
- Memory writes take one turn each. Do them only in calm overworld moments, never during dialog or battle.

*This block is updated over time by the evolution loop.*
