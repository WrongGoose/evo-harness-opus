# Strategic Guidance (v46)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **never verified**.
  - Rainbow: Erika beaten at step ~3750. She gave TM21.
- **Team:**
  - **BLASTOISE**, max HP **116**. Moves: TACKLE (slot 1), BITE (slot 2), BUBBLEBEAM, plus one more.
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01 CUT, TM01, TM21, **LIFT KEY (verified in bag at step 3896)**.
- **Healing items:** about 2 SUPER POTIONs (check the bag), PARLYZ HEAL ×3, AWAKENING ×2.
- **Rocket Hideout progress (via the Game Corner poster):**
  - B3F spinner maze is solved. Its stairs to B4F are at (19,18).
  - On **B4F**, you beat the Rocket guarding the LIFT KEY at (11,2) and picked the key up.
  - The B4F objects show **Giovanni at (25,3)** and the **SILPH SCOPE at (25,2)**.
- **Step 3900:** B4F at (10,3), HP 110/116, overworld.
- **Current milestone:** reach Giovanni and get the SILPH SCOPE.
  - Hypothesis: Giovanni's room is reached by the **elevator**, which needs the LIFT KEY.
  - Test it: run the planner to each elevator-door warp on B4F.
  - If none is reachable from this section, go back up the stairs and look for the elevator warp on B1F or B2F. Then ride it to B4F.

---

## What worked in steps 3851–3900 (keep doing it)

- **The spinner-aware BFS run in `run_code`, followed by a chunk of its path.** This solved B3F.
  - Every time the agent re-ran the planner from its actual position, the next chunk matched the prediction.
- **One-line `ANALYZE/PLAN` battle turns.** All of them were valid.
  - BUBBLEBEAM one-shot Koffing and Zubat.
- **Talking to the beaten Rocket again** made him drop the LIFT KEY. Facing the ball and pressing A picked it up.

## What wasted steps (fix these)

1. **About 14 wasted turns.** There were 6 empty or malformed calls ("ResponseAdapter object") at steps 3856–57, 3862 and 3898–99. There were also 8 turns of hand-tracing tiles or slides at steps 3851–52, 3864–66, 3873 and 3897.
   - **Every one of these came from reading map rows or tracing spinner slides in your head.**
   - **New hard rule:** in the overworld, if you do not already have a planner path in your last result, your call **is** the planner (`run_code`). Do not describe the map.
2. **Reconciling a diverged prediction by hand (steps 3863–3866).**
   - If your position differs from the prediction, **re-run the planner immediately**. Do not explain why it differed.
3. **Checking the bag through menus took 7 turns (steps 3890–3896).**
   - The state text already lists your items. Read it there.
   - Only open the bag if the item list is missing from the state text.
4. **Opening the party screen by mistake.** The START cursor remembers its last position (it was on POKéMON).
   - From POKéMON, `DOWN` once reaches ITEM. Read the screen before pressing A.

---

## Navigation: planner (USE THIS for any route of 3+ tiles, and on every spinner floor)

**Turn 1:** call `run_code` with the code below, with `args={"x":X,"y":Y}`. It prints the path and the predicted end position of each move. It presses nothing.

**Turn 2:** call `press_buttons` with the first chunk of `path`. Copy it exactly.
- **Spinner floors** (the map has arrows and `*`): use **at most 8 buttons** per chunk.
- **Normal floors:** use up to 16 buttons.

**Turn 3:** if the position equals the `pos_after` value for that chunk, press the next chunk. Otherwise, re-run the planner. Never analyze the difference.

```python
from collections import deque
d = tools['get_map_data'](); g = d['grid']
sx, sy = d['player']['x'], d['player']['y']
H = len(g)
warps = {(w['x'], w['y']) for w in d.get('warps', [])}
objs = {(o['x'], o['y']) for o in d.get('objects', []) if 'x' in o and 'y' in o}
T = (args.get('x'), args.get('y'))
spin = args.get('spin', 'HIDEOUT' in str(d.get('location','')).upper().replace(' ',''))
M = {'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
AR = {'↑':(0,-1),'↓':(0,1),'←':(-1,0),'→':(1,0)}
def tile(x,y):
    if y<0 or y>=H or x<0 or x>=len(g[y]): return '#'
    return g[y][x]
def free(x,y):
    if (x,y)==T or (x,y) in warps: return True
    if (x,y) in objs: return False
    return tile(x,y) in '.~DI*' or (spin and tile(x,y) in AR)
def step(x,y,dx,dy):
    nx,ny=x+dx,y+dy; c=tile(nx,ny)
    if not spin:
        if (nx,ny)==T or (nx,ny) in warps: return (nx,ny)
        if (nx,ny) in objs: return None
        if c in '.~DI' or (c=='↓' and dy==1) or (c=='←' and dx==-1) or (c=='→' and dx==1): return (nx,ny)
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
p=None; pos=[]
if T in prev:
    p=[]; n=T
    while prev[n] is not None:
        pr,b=prev[n]; p.append(b); pos.append(n); n=pr
    p=p[::-1]; pos=pos[::-1]
result={'pos':[sx,sy],'spin':spin,'reachable':p is not None,'path':p,'pos_after':pos}
print(result)
```

**Reading the result:**

| Result | Next turn |
|---|---|
| `reachable` true | Press the first chunk of `path`. The expected end position is `pos_after[chunk_len-1]`. |
| `reachable` false | Try another candidate target, for example another warp tile or a tile next to the target. |
| Every candidate on this floor is unreachable | Go back to the stairs you came from and plan from the other floor. |
| You stop early | A trainer or dialog interrupted you. Handle it (`A×6`), then re-run the planner. |

**Note:** the slide rule (slide until `*`, a warp or a wall) is a hypothesis. It matched most moves on B3F. If one chunk misses, just re-plan from where you are.

---

## Plan from here

1. **Find the elevator.**
   - Run the planner to each warp on B4F that is not the B3F stairs.
   - If a warp is reachable, go there. Inside the elevator, face the panel, press A, choose B4F, then exit.
   - Store "verified: B4F elevator at ...".
2. **If no warp is reachable from this section:**
   - Plan to the stairs at the B4F arrival point (around (19,10)) and go up.
   - Repeat floor by floor, looking for elevator warps on B2F and B1F.
   - **Store each floor's stairs and elevator coordinates in memory as soon as you see them**, so the way back needs no re-planning.
3. **Before Giovanni:**
   - Make sure HP is above 100. Use a SUPER POTION out of battle if needed.
   - Hypothesis: his team is Ground/Rock/Normal, so **BUBBLEBEAM** is the main move.
   - Heal in battle below 55.
4. **After the win:**
   - Press `A×6`.
   - Pick up the SILPH SCOPE: face the ball, press A, and confirm it appears in the item list.
   - Store "verified: SILPH SCOPE obtained".
   - Hypothesis: the scope is needed in Lavender Town's tower. The Lavender Center is at (3,5).
5. **Badge check** on a calm turn: START → TRAINER CARD.
   - If the Thunder Badge is missing, go to Vermilion Gym (door (12,19)).
6. **If you white out:**
   - Press `A×6`, then `B×4`.
   - Store "verified: whiteout → <place>".
   - Restock, then return using the stored routes and the hideout memory.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons or planner target> → expect <change>.` Then make exactly one call.
2. **Banned:**
   - reasoning over 30 words,
   - **reading map rows, counting tiles or tracing slides** (use the planner instead),
   - explaining why a prediction diverged,
   - parallel calls,
   - text after the call,
   - calling `goto`, `nav2`, `skill_0001` or any skill that returned "not found" or "no executable code".
3. **Default actions when unsure:**
   - Overworld: run the planner.
   - Dialog: press `["A"]`.
   - Menu: press `["B"]`.
   - A small valid action always beats an empty turn.
4. **Blocked move:** shift one tile perpendicular and try again. After 3 failures, run the planner.
5. **Trust the state text** (HP, item list, coordinates) over your beliefs. Verify items from the state's item list, not by opening the bag.
6. **Dialog:**
   - Speeches and battle text: `A×6`.
   - After receiving an item: `B×6`.
7. **Ignore** the "coordinates unchanged" and "possible loop" warnings during battles, dialog and menus.
8. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Battle rules (one `press_buttons` per turn, at most 6 buttons)

### Wild battles: run
- `A`, then `DOWN, RIGHT, A`, then `A`.
- If you "can't escape", press `A` and try RUN again.

### Trainer battles

**Moves:**
- **BUBBLEBEAM** is the default (STAB). It one-shot Koffing and Zubat.
- Use **BITE** against Grass, Water and Psychic types.

**Move cursor:**
- The move cursor resets to TACKLE at the start of each battle, then is remembered.
- After using an ITEM, press `UP` to get back to FIGHT.

**"Will you switch?":** press `DOWN, A` once. Do not repeat it on the next turn.

**Status:**
- SLP → AWAKENING.
- PAR → PARLYZ HEAL. Cure on the very next turn.
- Exception: if HP is also below 45, use SUPER POTION first.

**In-battle item use (verified):**
1. From the battle menu, press `DOWN, A` to open ITEM.
2. Scroll to the item.
3. Press `A` on the item, then `A` on Blastoise. A SUPER POTION restores +50 HP.

**After a battle:**
1. Press `A×6`.
2. **Talk to the beaten Rocket once.** They may drop key items (verified: the LIFT KEY).
3. If HP < 65 or there is a status, use an item via START → ITEM.

**Evolution:** press `A` only. Never press B.

**Move-learn prompt:** never forget BITE or BUBBLEBEAM. Forgetting TACKLE is fine.

### HP thresholds (Blastoise max 116)

| Situation | Heal below |
|---|---|
| Wild battle | 35 |
| Rocket or Gym trainer | 60 |
| Leader or boss (Giovanni) | 55 in battle; start above 100 |
| SLP or PAR | Cure at once |

---

## Verified Rocket Hideout facts (store in memory if missing)

- **Entrance:** the Game Corner poster at (9,4). Face it from (9,5) and press A.
- **Spinner floors:**
  - Arrow tiles push you. You mostly stop on `*` or at a wall.
  - The planner with `spin` set handles them. Re-plan after every chunk.
- **B3F:** the stairs to B4F are at (19,18). You arrive on B4F at (19,10).
- **B4F:**
  - The LIFT KEY Rocket was at (11,2) (beaten).
  - Giovanni is at (25,3) and the SILPH SCOPE at (25,2).
  - The elevator location is still unknown. Discover it and store it.

## Verified Celadon facts

**Doors:**
- **Pokémon Center door (41,9).** You enter at (3,7) and exit to (41,10).
- **Game Corner door (28,19).** Enter with UP from (28,20); you arrive at (15,17).

**Routes (proven button plans):**

| From → to | Route |
|---|---|
| Pokémon Center (41,10) → Game Corner | West to x=36, down column 36 to row 20, west to x=28, UP. |
| Gym door (12,28) → Pokémon Center | Down to row 34, east to (35,33), CUT (35,32) facing UP, up to row 28, west to (25,28), up to row 23, east to (36,23), up column 36 to row 10, east to x=41, UP. Do not go east to x=47: a tree blocks it. |

**Celadon Mart:**
- 1F exit (16,7) leads to Celadon City (10,14).
- 1F stairs (12,2) connect to 2F stairs (12,1).

**Mart 2F item clerk:**
- Stand at (5,5), face UP, press A.
- Prices: SUPER POTION ¥700 (2nd in the list), PARLYZ HEAL ¥200, AWAKENING ¥200.
- To leave the shop: `DOWN×2` to QUIT, then `A`, then `B×2`.

**Trees regrow** when the map reloads. Expect to CUT again.

## Verified procedures

**Pokémon Center:**
1. Press `UP×4` from the door.
2. In one call, press `A×8`.
3. Next call, press `B×4`.
4. Then press `DOWN×5` to exit.

**CUT:**
1. Face the tree and press `START`.
2. Read the cursor and move it to POKéMON, then press `A`.
3. Move to PARAS, then press `A, A`.
4. Press `A×3` to clear the text.

**Cursors:** START, party, bag, shop and move cursors remember their last position. Read the screen before pressing A.

## Other verified locations

- **Cerulean City:** Center (19,17), Mart (25,25), east exit (39,16).
- **Lavender Town:** Center (3,5), west exit (0,7) → Route 8.
- **Vermilion City:** Gym (12,19). The Mart sells PARLYZ HEAL and SUPER POTION.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **What to store now, on calm turns:**
  - the hideout entrance,
  - B3F and B4F stairs,
  - LIFT KEY obtained,
  - the elevator location once found,
  - the Giovanni result.
- **Optional, on a calm turn and at most once:** save the planner code as a new skill.
  1. Call `process_skill add` with `id:"bfs_path"` and the `code` field.
  2. On the next turn, call `process_skill read bfs_path` and confirm the `code` field exists.
  3. If it is missing, keep using run_code.
- **When stuck:** after 3 identical failures, change the action.
- Use `read_guide` only if there is no new story milestone by about step 4600.

---

*This block is updated over time by the evolution loop.*
