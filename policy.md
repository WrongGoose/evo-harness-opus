# Strategic Guidance (v74)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (6):** Boulder, Cascade, Thunder, Rainbow, Soul, Marsh.
  - Still missing: **Volcano (Cinnabar)** and **Earth (Viridian)**.
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone.
  - SURF, STRENGTH, CARD KEY.
  - Silph Co. (MASTER BALL), Saffron Gym.
  - Surfed Route 21 to Cinnabar.
- **Now (step 6700):**
  - You are in **PokemonMansion1f at (2,6)**, facing UP at the statue switch (2,5).
  - The "secret switch" dialog is open.
  - HP is 161.
- **Team:**
  - BLASTOISE, about Lv50. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4). Keep these moves.
  - Paras knows CUT.
- **Key items:** CARD KEY, S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, HELIX FOSSIL, TOWN MAP, RARE CANDY, MASTER BALL, TMs.

---

## Immediate plan (one call per turn)

1. **Finish the switch dialog now.**
   - Press `["A","A","A"]`. The YES cursor is the default.
   - Expected result: the context returns to overworld.
   - If the context is still dialogue, press `["B","B"]`.
2. **Save the switch lesson.** On the first overworld turn, make one `process_memory` add. See Knowledge management.
3. **Go to the B1F warp area near (21,23).**
   - Use PATH CODE with `args={'x':21,'y':23,'block':[[14,3],[15,3]]}`. Add any barrier tile you have seen to `block`.
   - Press the first 8 buttons it returns.
   - The gate at (24,13)/(25,13) should now be open, because the switch was toggled. Test it by walking DOWN through it once.
   - If (24,13) is still blocked, the switch toggled the wrong way. Go back to (2,6), face UP, and press `A,A,A` again.
4. **Explore the Mansion floors.**
   - On each floor, first run WARP LIST.
   - Treat every statue as a switch: stand **below** it, face UP, and press A.
   - Expected reward: the Gym key (hypothesis: SECRET KEY).
   - Check that the bag list changes after picking up any `O` item.
5. **Heal, then take the Cinnabar Gym.**
   - Heal at the Cinnabar Center.
   - Use SURF (1) on fire types.
   - Start the leader fight above 125 HP.
6. **Return to Viridian.**
   - Surf north via Route 21 to Pallet, then take Route 1 north.
   - Test whether the Viridian Gym opens.

**WARP LIST (`run_code`):**
```python
d=tools['get_map_data']()
result=[(i+1,w['x'],w['y'],w.get('dest_map')) for i,w in enumerate(d.get('warps',[]))]
```

---

## Empty-turn rule (still the #1 risk)

**What went wrong (steps 6651–6700):**
- There were **12 empty turns**: 6657, 6660, 6666, 6669, 6670, 6681, 6691, 6694, 6695, 6698, 6699 and 6700.
- The causes:
  - Tracing grid rows in prose (6666, 6670, 6681).
  - Guessing what a sprite on screen is (6657, 6669).
  - Trying to recall "pokered" source code (6694, 6695).
  - Sitting in an open dialog box without pressing anything. This happened 3 times in a row (6698–6700).

**Hard rules:**
1. **Reasoning has at most 2 sentences and no more than 2 coordinate pairs.**
   - Never trace map rows or columns in reasoning.
   - Never recall game source code or remembered game data.
   - Run PATH CODE or WARP LIST instead.
2. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make the call and write nothing after it.
3. **If the previous step was empty, this turn is one call from the defaults table, with at most 15 words of reasoning.**
4. **When the context is `dialogue` or `battle`, or a menu is on screen, the call is `press_buttons`.**
   - Use `["A","A","A"]` if unsure.
   - Never deliberate inside a dialog.
5. **If you are unsure what an object or sprite is,** do not think about it. Add its tile to PATH CODE `block` and route around it.

## Defaults when unsure

| Situation | Default action |
|---|---|
| Context is dialogue (any dialog) | `["A","A","A"]` |
| Repeat or locked text | `["B","B"]` |
| Trainer or battle text | `["A","A","A"]` |
| Move list open vs a water foe | Read the ▶ cursor, then UP/DOWN to STRENGTH, then `A×4` |
| "Will you change Pokémon?" or "about to use" | `["B"]` |
| Menu or bag you don't need | `["B","B","B"]` |
| Overworld, target known | PATH CODE (preferred), or `nav_to` |
| Overworld, target unknown | WARP LIST |
| Map shows walkable but you are blocked | Add the tile to `block`, then rerun PATH CODE |
| `nav_to` error `'grid'` | Do **not** retry more than once. Use PATH CODE. |
| `nav_to` "no path" on a ledge route | Target an intermediate tile past the ledge |
| No path and the map has pads | PAD GRAPH |
| No path, no pads | GATE+WARP SCAN, or a switch (see below) |
| At a map edge and the map didn't change | Shift one tile sideways, then press the edge direction ×2 |

---

## Verified lessons

**Pokémon Mansion switches (verified at step 6696):**
- Pressing A on the statue at (2,5) **from the side (3,5), facing LEFT, did nothing**. This was tried 4 times.
- Pressing A **from below, at (2,6) facing UP,** opened "secret switch".
- **Rule:** to press a switch, stand directly below the statue, face UP, and press A. Then press `A,A,A` to choose YES.
- Each press **toggles** the gates. Opening one barrier can close another.
- Gates seen so far:
  - (14,3)/(15,3) on row 3, near the middle.
  - (24,13)/(25,13), which leads to the B1F warp side.
- **The ASCII grid shows switch gates as walkable `.`**. Your blocked-movement result and the screenshot are the truth. Pass these tiles in PATH CODE `block`.
- Detour around the (14,3) gate when it is closed: row 4 → row 1 → (11,1) → row 2 → (4,2). This worked at step 6686.

**Wild battles (very frequent in the Mansion):**
- The verified escape uses 3 calls: `A`, then `DOWN,RIGHT,A`, then `A`.
- **Hypothesis to test once:** do it in one call with `["B","B","DOWN","RIGHT","A","B","B","B"]`.
  - B advances text and does nothing on the battle menu.
  - Expected result: the context becomes overworld.
  - If it works, store it as verified and always use it. If it fails, go back to the 3-call method.

**Start menu cursor:**
- The cursor remembers its last position. Press `START` alone and read the ▶ before pressing `A`.
- If you land in the POKéDEX, `B, DOWN, A` reaches the party screen.

**Ledges:** a long `nav_to` returns "no path" across ledges. Use a nearer target past the ledge.

**CUT:**
1. Stand next to the tree and face it.
2. Press `START`, then go to POKéMON → PARAS, then `A`, `A`, `A`, `A`.
3. Press `B,B`.

**SURF:**
1. Face the water.
2. Press `START`, then go to POKéMON → BLASTOISE, then `A,A`.
3. Press `A` past "got on".

**Warp ids:** `dest_warp_id` N means warp list entry **N-1**.

**Pad chains:** a `no path from (x,y)` result with a new position means you took a pad. Continue from there.

**Card Key gates (`G`):**
1. Stand next to the gate and face it.
2. Press `A`, then `["B","B"]`.

**Trainers:**
- A `stuck` result may mean a trainer spotted you.
- Beaten trainers block their tile. Treat them as walls.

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

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run.** See Verified lessons for the button sequence.

**Trainer move choice:**

| Foe | Move |
|---|---|
| Normal types and weak birds | BUBBLEBEAM (3) or STRENGTH (4) |
| Fire, rock or ground types (Cinnabar, Mansion) | SURF (1) |
| Water foes | STRENGTH (4) |
| Grass foes | STRENGTH (4), with BITE (2) as the backup |
| Psychic foes, strong foes, leaders | SURF (1) |

**Picking a move:**
- `A×4` reuses the remembered move.
- To change moves, press `A` and read the ▶ cursor. Then, in **one** call, press UP/DOWN to the move and `A×4`.

**Switch prompt after a foe faints:** press `A×6`, then press `["B"]` until the next foe appears.

**Move-learn prompt:** `A×3`, then `B`, then `A×3`. Never forget SURF, BITE, BUBBLEBEAM or STRENGTH.

**Item use:**
- First find the item's index with `run_code`.
- In battle: `DOWN, A`, then the counted DOWNs, then `A×3`.
- Out of battle: `START`, then go to ITEM, then the counted DOWNs, then `A×4`, then `B×3`.

**Heal thresholds:**

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer | 70 |
| Gym leader or boss | Start above 125 |

- **Status cures:** PSN → ANTIDOTE, SLP → AWAKENING, PAR → PARLYZ HEAL. Cure paralysis before any boss.
- **If you black out:** note where you woke up, store it, and walk back.

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| Text after "received X" | `B×6` |
| Trainer speech | `A×6` |
| Foe fainted / EXP text | `A×6` |
| Victory / prize / badge text | `A×10`, then `A×6,B×4` |
| Switch prompt ("Press it?") | `A×3` |

---

## Skills

**`nav_to` returned `'grid'` errors on every Mansion call this window. In the Mansion, use PATH CODE first.**

| `nav_to` result | Meaning |
|---|---|
| `arrived` | It arrived. |
| `map changed to X` | You took a warp. Store the link. |
| `no path from (x,y)` with a new position | You took a pad. Continue from there. |

- The skill library does not accept changes. Do not add or update skills.

**PATH CODE (`run_code`):**
- Pass `args={'x':X,'y':Y,'block':[[x,y],...]}`.
- Optionally add `'warps_ok':True` to allow stepping onto pads.
- Next turn, press the first 6–8 buttons.
- If a wild battle interrupts, rerun PATH CODE from your new position afterward.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];TX,TY=args['x'],args['y']
WP=set() if args.get('warps_ok') else {(w['x'],w['y']) for w in d.get('warps',[])}
BL={tuple(b) for b in args.get('block',[])}
s=(p['x'],p['y']);prev={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==(TX,TY):break
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        n=(c[0]+dx,c[1]+dy)
        if n in prev or n in BL or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        if n==(TX,TY) or (g[n[1]][n[0]] in '.~DW' and n not in WP):prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:result='NO PATH'
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append(prev[c][1]);c=prev[c][0]
    result=path[::-1]
```
- PATH CODE treats `W` as walkable for surfing. On land, check that the path avoids `W`.

---

## Navigation reference

**Pokémon Center:**
- Call 1: `UP×4, A×8`.
- Call 2: `A×5, B×5`.

| City | Center location |
|---|---|
| Lavender | (3,6) + UP |
| Celadon | (41,9) |
| Cerulean | (19,17) |
| Fuchsia | (19,28) + UP |
| Saffron | (9,29) |
| Viridian, Cinnabar | Find it with WARP LIST, then store it. |

**Known routes (verified):**
- **Pallet → Cinnabar:**
  1. SURF from Pallet (8,15), facing LEFT.
  2. `DOWN×4` → Route 21.
  3. Stay at x=8 and press `DOWN×10` repeatedly.
- **Viridian ↔ Pallet:** Viridian (20,35) → Route 1 → Pallet (10,1).
- **Route 2 → Viridian:**
  1. CUT the tree at (12,68) from (13,68).
  2. Walk from (8,71) DOWN → Viridian (18,1).

## Knowledge management

- Memory writes take one turn each. Do them only in calm overworld moments.
- **On the next overworld turn,** make one `process_memory` add with these entries:
  1. "verified: Mansion statue switch at (2,5). A from the side (3,5) does nothing. Stand below at (2,6), face UP, and press A, then A×3 for YES. It toggles gates (14,3)/(15,3) and (24,13)/(25,13). The grid shows gates as walkable."
  2. "verified: nav_to gives a 'grid' error inside the Mansion. Use PATH CODE with a block list."
  3. Any Cinnabar warps (Center, Gym, Mansion, Mart) not stored yet.
- On each new Mansion floor, store its warps and switches in one call.

*This block is updated over time by the evolution loop.*
