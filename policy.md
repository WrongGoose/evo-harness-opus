# Strategic Guidance (v54)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **never verified**.
  - Rainbow: Erika beaten at ~3750.
- **Story done:**
  - Giovanni at the Rocket Hideout.
  - Pokémon Tower.
  - POKé FLUTE received.
  - Route 12 Snorlax woken, beaten and gone.
- **Team:**
  - **BLASTOISE Lv42-ish**, max HP **138**.
  - Moves, in slot order: 1 SKULL BASH, 2 BITE, 3 BUBBLEBEAM, 4 WATER GUN.
  - Paras knows CUT.
- **Key items (verified):** S.S. TICKET, HM01, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs.
- **Verified route:** Route 12 south → Route 13 → (Route 13 west edge (0,6) ↔ Route 14 east edge (19,6)) → **Route 14**.
- **Step 4700:**
  - On **Route 14 at (19,6)**, HP 98/138.
  - A beaten Bird Keeper stands at **(15,6)**. The planner said "unreachable" toward the south and west.
- **Current milestone:** reach **Fuchsia City** and win the 5th badge.
  - Expected route (a hypothesis): Route 14 south → Route 15 west → Fuchsia.

---

## Lessons from steps 4651–4700

1. **Battling is fine.** WATER GUN one-shot Pidgey and Spearow, and two-shot Fearow.
2. **`A, A, DOWN, A` on "about to use X" did NOT work in one turn.** The YES/NO box appears late and the inputs were eaten. Every new foe cost 3–4 turns.
   - New hypothesis: in Gen 1, `B` both advances text and answers NO.
   - From "about to use X!", press **`B, B, B, B`**. Expect the FIGHT menu with Blastoise still out.
   - If it works, store "verified: about-to-use → B×4 declines switch".
   - If the party screen opens instead, press `B` once.
3. **Steps 4688–4700 were wasted: 12 turns of reading map rows plus 4 malformed calls.** This happened right after the planner said unreachable. The planner gave you `blockers`; you ignored them and traced rows by hand.
   - **Hand row-tracing is banned.** Use the `cut` / `ignore_npc` diagnostics below.
4. **Pasting the long planner code into `run_code` every time causes malformed calls.** Save it **once** as an executable skill (`nav`) and call `run_skill` from then on.
5. **No memory written for 100 steps.** Write one entry on the next calm overworld turn.

---

## FIRST THING TO DO NOW (Route 14 blockage)

1. **If `nav` is not in the SKILL LIBRARY:** call `process_skill` add with `id:"nav"` and the code below, copied exactly. Do this once.
2. Run **`run_skill nav {"edge":"south","dry":true}`**.
   - If it is reachable, run it again without `dry`.
3. If it is unreachable, run **`{"edge":"south","dry":true,"cut":true}`**.
   - If a path appears now, a CUT tree is in the way. `blockers` / the path shows where.
   - Walk to the tile next to the tree, face it, and use CUT (procedure below). Then re-run nav.
4. If it is still unreachable, run **`{"edge":"south","dry":true,"ignore_npc":true}`**.
   - If a path appears only now, the beaten trainer at (15,6) really is the only blocker.
   - Stand next to him, face him, press `A×4`, then try to walk past. Note: blocked NPCs never move in Gen 1.
   - Then try the **west** edge, and targets in the grass (`~`) areas, using `cut:true` too.
5. If all of these fail, call `read_guide` once and describe what you tried. Do not spend more than 6 turns on steps 2–4.
6. **Never trace rows by hand.**

---

## Navigation skill `nav` (save once, then always `run_skill`)

**Args:**
- `x`, `y`: a target tile, **or**
- `edge`: `south` / `north` / `west` / `east`, optionally with `xmin` / `xmax` / `ymin` / `ymax` filters.
- `dry`: true means plan only, with no presses.
- `cut`: true treats trees as walkable (a diagnostic).
- `ignore_npc`: true treats NPCs as walkable (a diagnostic).
- `max`: the most steps to walk.

**What it does:**
- It walks the path itself, checking position after every step.
- It stops on a map change, a trainer encounter or going off-path.
- After it fully reaches an edge tile, it presses the edge direction.

**Reading the result** (shown next turn under RESULTS FROM PREVIOUS STEP):

| `stop` | Meaning / next action |
|---|---|
| `edge_pressed` / `map_changed` | Check the new location and store the connection in memory. |
| `blocked` with dialog on screen | A trainer spotted you. Battle, then re-run nav. |
| `blocked` / `off_path` with no dialog | Re-run nav once. If it repeats, check `blockers`. |
| `done` with `walked < len(path)` | Re-run nav (`max` was hit). |

```python
from collections import deque
s0 = tools['get_game_state'](); loc0 = s0.get('location')
d = tools['get_map_data'](); g = d['grid']
sx, sy = d['player']['x'], d['player']['y']
H = len(g)
ign = args.get('ignore_npc', False); cut = args.get('cut', False)
warps = {(w['x'], w['y']) for w in d.get('warps', [])}
objs = set() if ign else {(o['x'], o['y']) for o in d.get('objects', []) if 'x' in o and 'y' in o}
WALK = '.~DI' + ('t' if cut else '') + ('N' if ign else '')
T = (args.get('x'), args.get('y'))
E = args.get('edge')
spin = args.get('spin', 'HIDEOUT' in str(d.get('location','')).upper().replace(' ',''))
M = {'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
AR = {'↑':(0,-1),'↓':(0,1),'←':(-1,0),'→':(1,0)}
def tile(x,y):
    if y<0 or y>=H or x<0 or x>=len(g[y]): return '#'
    return g[y][x]
def free(x,y):
    if (x,y)==T or (x,y) in warps: return True
    if (x,y) in objs: return False
    return tile(x,y) in WALK+'*' or (spin and tile(x,y) in AR)
def step(x,y,dx,dy):
    nx,ny=x+dx,y+dy; c=tile(nx,ny)
    if not spin:
        if (nx,ny)==T or (nx,ny) in warps: return (nx,ny)
        if (nx,ny) in objs: return None
        if c in WALK or (c=='↓' and dy==1) or (c=='←' and dx==-1) or (c=='→' and dx==1): return (nx,ny)
        return None
    if not free(nx,ny): return None
    x,y=nx,ny; seen=set()
    while tile(x,y) in AR and (x,y) not in seen:
        seen.add((x,y)); ddx,ddy=AR[tile(x,y)]
        while True:
            if tile(x,y)=='*' or (x,y) in warps: break
            if tile(x,y) in AR: ddx,ddy=AR[tile(x,y)]
            if not free(x+ddx,y+ddy): break
            x,y=x+ddx,y+ddy
        break
    return (x,y)
prev={(sx,sy):None}; q=deque([(sx,sy)])
while q:
    x,y=q.popleft()
    if (x,y)!=(sx,sy) and ((x,y) in warps or (x,y)==T): continue
    for b,(dx,dy) in M.items():
        n=step(x,y,dx,dy)
        if n and n not in prev:
            prev[n]=((x,y),b); q.append(n)
if E:
    for (x,y) in prev:
        if not (args.get('ymin',-1)<=y<=args.get('ymax',9999) and args.get('xmin',-1)<=x<=args.get('xmax',9999)): continue
        if (E=='south' and y==H-1) or (E=='north' and y==0) or (E=='west' and x==0) or (E=='east' and x==len(g[y])-1):
            T=(x,y); break
p=None; pos=[]
if T in prev:
    p=[]; n=T
    while prev[n] is not None:
        pr,b=prev[n]; p.append(b); pos.append(n); n=pr
    p=p[::-1]; pos=pos[::-1]
result={'pos':[sx,sy],'target':T,'reachable':p is not None,'path':p,'connections':d.get('connections')}
if cut and p: result['trees_on_path']=[q2 for q2 in pos if tile(*q2)=='t']
if ign and p: result['npcs_on_path']=[q2 for q2 in pos if tile(*q2)=='N' or q2 in {(o['x'],o['y']) for o in d.get('objects',[]) if 'x' in o}]
if p is None:
    names={(o['x'],o['y']):str(o.get('name',o.get('sprite','?'))) for o in d.get('objects',[]) if 'x' in o and 'y' in o}
    cands=set(names)|{(x,y) for y in range(H) for x in range(len(g[y])) if g[y][x] in 'ONt'}
    bl=[]
    for (ox,oy) in cands:
        for b,(dx,dy) in M.items():
            st=(ox-dx,oy-dy)
            if st in prev:
                bl.append({'obj':(ox,oy),'name':names.get((ox,oy),tile(ox,oy)),'stand':st,'face':b}); break
    result['blockers']=bl
if p and not args.get('dry') and not cut and not ign:
    lim=args.get('max', 8 if spin else 24); walked=0; stop='done'; last=(sx,sy)
    for i,b in enumerate(p[:lim]):
        for attempt in range(2):
            tools['press_buttons'](buttons=[b], reasoning='nav')
            s=tools['get_game_state'](); pp=s.get('player_position') or {}
            cur=(pp.get('x'),pp.get('y'))
            if cur!=last or s.get('location')!=loc0: break
        if s.get('location')!=loc0: stop='map_changed'; break
        if cur==last: stop='blocked'; break
        if cur!=tuple(pos[i]): stop='off_path'; break
        walked+=1; last=cur
    if stop=='done' and walked==len(p) and E:
        tools['press_buttons'](buttons=[{'south':'DOWN','north':'UP','west':'LEFT','east':'RIGHT'}[E]], reasoning='edge')
        stop='edge_pressed'
    result.update({'walked':walked,'stop':stop,'final':list(last)})
print(result)
```

**If `nav` errors:**
1. Read the traceback.
2. Fix it with `process_skill` update.
3. As a last resort, run the same code in `run_code` with `dry` and press the chunks manually: up to 16 buttons per turn, at most 8 on spinner floors.

**When `reachable` is false:**
- **Item ball (`O`):** go to `stand`, press `face`, `A`, then `B×4`. Check the bag.
- **Unbeaten trainer:** talk to them.
- **`t`:** CUT.
- **Gate or house:** target the warp tile itself.
- **Then** use the `cut` / `ignore_npc` diagnostics.

**To talk to an NPC:** use nav to reach the adjacent tile, press the direction that faces them, then press `A×8`.

The "same location" and "coordinates unchanged" warnings during battles, dialog, menus and `run_code` are expected. Ignore them.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons or nav args> → expect <change>.` Then make exactly **one** call, always with a non-empty `buttons` array or `args`.
2. **Banned:**
   - reasoning over 30 words,
   - reading map rows or counting tiles (this cost 12 turns at 4688–4700),
   - guessing about connections,
   - parallel calls,
   - text after the call,
   - empty or malformed calls,
   - re-pasting long code when a saved skill exists.
3. **Defaults when unsure:**
   - Battle, dialog or a transition screen: `press_buttons ["A"]`.
   - Overworld: `run_skill nav`.
   - Menu: `["B"]`.
4. **When an action fails the same way twice, change it.**
5. **Trust the state text** (HP, item list, coordinates, move names).
6. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Text batching (one turn each)

| Screen shows | Press |
|---|---|
| Trainer pre-battle speech | `A×6` |
| "X wants to fight" / "Go! BLASTOISE!" | `A, A, A` |
| FIGHT menu, cursor already on the wanted move | `A, A` |
| "Foe X fainted!" / EXP text (trainer battle) | `A×3` |
| **"Trainer is about to use X!"** | **`B, B, B, B`** (testing). Fallback: `A`, then `DOWN, A` when YES/NO is visible. |
| YES/NO switch prompt visible | `DOWN, A` (or `B`) |
| "Foe X fainted!" (wild battle) | `A×6` |
| Victory / prize / post-battle speech | `A×10`, then `A×5` if text remains |
| NPC or story speech | `A×8`, then `B×4` if an item was received |
| Level-up stats box | `A×3` |

**Move-learn prompt:**
- Never forget BUBBLEBEAM or BITE.
- SKULL BASH (slot 1) or WATER GUN may be forgotten.

---

## Plan from here

1. **Solve the Route 14 blockage** using "FIRST THING TO DO NOW".
2. **On the first calm turn:**
   - Store "verified: Route13 west edge (0,6) ↔ Route14 east edge (19,6)".
   - If HP is below 70, use a SUPER POTION.
3. **Route 14 → south / west → Route 15 → Fuchsia.**
   - Use nav with an edge, and battle trainers as they appear.
   - Store each new connection.
4. **Fuchsia City:**
   - Heal at the Center.
   - Store the Center and Gym coordinates.
   - Gym leader: Poison is expected, so use BUBBLEBEAM. Enter with HP above 110.
5. **On a calm turn, check START → TRAINER CARD for the Thunder Badge.**
   - If it is missing, it is in the Vermilion Gym at (12,19), behind a CUT tree.
6. **If you white out:** press `A×6`, then `B×4`, and store where you woke up.

---

## Battle rules (one `press_buttons` per turn, at most 10 buttons)

### Wild battles: run
- Press `A`, then `DOWN, RIGHT, A`, then `A`.
- If you "can't escape", try RUN again.

### Trainer battles

In a fresh battle the cursor is on slot 1 (SKULL BASH). In Gen 1, BITE is a Normal-type move.

| Foe | Move | Inputs from a fresh battle |
|---|---|---|
| Weak route Pokémon (Pidgey, Spearow, Rattata, Fearow, etc.) | **WATER GUN** | `A, DOWN, DOWN, DOWN, A` |
| Strong or gym Pokémon; Rock, Ground, Fire, Poison | **BUBBLEBEAM** | `A, DOWN, DOWN, A` |
| Water, Grass, Dragon | **BITE** | `A, DOWN, A` |

- **Within a battle the move cursor is remembered.** If it is already on the right move, press `A, A`.
  - From BUBBLEBEAM: `UP` gives BITE, `DOWN` gives WATER GUN.
- Avoid SKULL BASH.
- **Choose a move only when the FIGHT/PKMN/ITEM/RUN menu is visible.**
- "Missed" is bad luck. Use the same move again.
- Voltorb and Electrode may Selfdestruct. Keep HP above 65.

### Status
- SLP → AWAKENING.
- PAR → PARLYZ HEAL, on the very next turn.
- PSN → cure at a Pokémon Center, or with ANTIDOTE.

### Item use
- **In battle:** `DOWN, A` (ITEM), scroll to the item, `A` on the item, `A` on Blastoise.
- **Out of battle:** `START`, ITEM, scroll, `A, A, A, A`, then `B, B, B`.

### HP thresholds (max 138)

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer, mid-battle | 60 |
| Out of battle, before walking on | 70 |
| Boss or gym | 60 in battle; start above 110 |

---

## Verified locations and routes

**Celadon → Lavender:**
1. Route 7.
2. Underground Path along row 4, then row 2, to (47,2).
3. Route 8.
4. Lavender (0,8).

**Lavender Town:**
- Center (3,5).
- Mr. Fuji's house: exit by walking DOWN to (2,7).
- Tower door: walk UP from (14,6).
- South exit leads to Route 12 (9,0).

**Route 12:**
- From (9,0), the gate warp is at (10,15). Go through Gate 1F with `DOWN`, then `DOWN×8` to come out at (10,22).
- Snorlax: gone.
- The southern part leads to Route 13.

**Route 13:**
- Runs west. Trainers near (51,10), (48,11) and (27,10) are beaten.
- An NPC stands at (12,4).
- West edge (0,6) leads to Route 14 (19,6).

**Route 14:**
- Entry at (19,6).
- Beaten Bird Keeper at (15,6). He blocks the gap at row 6/7. Being solved.

**Pokémon Tower:**

| Floor | Stairs / notes |
|---|---|
| 1F | Stairs at (18,9) |
| 3F | Stairs at (18,9) |
| 4F | Stairs at (3,9) |
| 5F | Stairs at (18,9). Heal tile at (11,9). |
| 6F | Stairs at (9,16) |

**Celadon:**
- Center (41,9).
- Mart 2F: stand at (5,5), face UP. SUPER POTION.

**Other cities:**
- Cerulean: Center (19,17), Mart (25,25).
- Vermilion: Gym (12,19).

## Verified procedures

**Pokémon Center:**
1. Press `UP×4` from the door.
2. Press `A×8`.
3. Press `B×4`.
4. Press `DOWN×5` to leave.

**CUT:**
1. Face the tree.
2. Press `START`.
3. Go to POKéMON, then PARAS, then press `A, A`.
4. Press `A×3`.

**POKé FLUTE:**
- `START, A`, scroll to POKé FLUTE (just above CANCEL), then `A, A`.

**Cursors:** START, party, bag, shop and move cursors remember their last position.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Write one entry on each calm overworld turn** until this backlog is cleared:
  1. Route 13 ↔ 14 connection.
  2. How the Route 14 blockage was solved.
  3. The "about to use" B×4 result.
  4. That the `nav` skill exists and how to use it.
  5. The Fuchsia Center and Gym coordinates.
- **When stuck:** after 2 identical failures, change the action. After 6 turns on one obstacle, use the diagnostics, then `read_guide`.

---

*This block is updated over time by the evolution loop.*
