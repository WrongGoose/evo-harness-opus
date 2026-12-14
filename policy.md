# Strategic Guidance (v47)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **never verified**.
  - Rainbow: Erika beaten at ~3750. She gave TM21.
- **Team:**
  - **BLASTOISE**, levelled up at step 3986. Max HP is now **119**. Moves: TACKLE (slot 1), BITE (slot 2), BUBBLEBEAM (slot 3), plus one more.
  - Blastoise is **POISONED** (since ~3953). It loses HP while you walk.
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01 CUT, TM01, TM21, LIFT KEY.
- **Healing items:**
  - **POTION ×5** (+20 HP each). This is verified: the bag had POTION ×7 and you used 2.
  - Probably about 2 SUPER POTIONs (+50).
  - PARLYZ HEAL ×3, AWAKENING ×2.
  - **No ANTIDOTE** seen. Read the state's item list to confirm.
- **Rocket Hideout B4F (verified this window):**
  - The gate at (24–25,11) has **two guard Rockets** at (23,12) and (26,12) in front of it.
  - The gate stayed **closed** until **both** were beaten. The Arbok Rocket was beaten at ~3962 and the Sandshrew/Ekans/Sandslash Rocket at ~3997. Then it opened.
  - Path through the gate: (24,12) → (24,3).
- **Step 4000:** at (24,3), **facing Giovanni at (25,3)**, HP 117/119 PSN. The SILPH SCOPE ball is at (25,2).
- **Current milestone:** beat Giovanni, then pick up the SILPH SCOPE.

---

## What worked in steps 3951–4000 (keep doing it)

- **Short ANALYZE/PLAN battle turns.** BUBBLEBEAM one-shot Sandshrew, Ekans and Sandslash.
- **The `DOWN, A` reply to "Will you switch?"** worked every time.
- **Re-running the planner after the gate opened.** One chunk of 12+ moves took you straight to (24,3).
- **Checking for an undefeated trainer when a path was blocked.** Talking to the nearby Rockets found the unbeaten one, and beating him opened the gate.

## What wasted steps (fix these)

1. **Out-of-battle healing took 11 turns (3964–3974).** It used 1–3 buttons per call.
   - **Batch it.** Once the bag cursor is on the potion, one call of `A, A, A, A` does all of this: use it, choose Blastoise, clear the text.
   - The next call is `B, B, B` to close the menus.
   - Plan for 4 turns total, not 11.
2. **Battle text crawled at `A×3` per turn while the foe missed or poison ticked (3952–3959).**
   - When text is showing, press `A×6`. Extra A presses on the battle menu just open FIGHT, which is harmless.
   - Then send `FIGHT + move` in the same or the next call.
   - Read the move cursor before choosing. At 3960 it was on TACKLE, because the cursor resets each battle.
3. **A planner chunk produced no movement at all (3976).** A closed gate or a barrier is not in the grid as a wall.
   - **Rule:** if a chunk leaves you on the same tile, do not re-press it.
   - Instead, look for unbeaten trainers or NPCs within 3 tiles and talk to each one, facing it and pressing A.
   - Then re-plan.
4. **One malformed or empty call (3954), and two long map-reading turns (3975, 3998).**
   - The default in battle is `["A"]`. In the overworld it is the planner.
   - Never read rows in your head.

---

## Plan from here

1. **Giovanni (now).** Press `A` to talk, then `A×6` through his speech.
   - Hypothesis: he has Onix, Rhyhorn and Kangaskhan (Rock/Ground/Normal).
   - **Use BUBBLEBEAM on everything.** If Kangaskhan resists or survives, keep using BUBBLEBEAM; BITE is the backup.
   - **Heal below 55 HP** with a SUPER POTION in battle. Poison keeps ticking in battle, so heal a little earlier than usual.
   - Answer "Will you switch?" with `DOWN, A` once.
2. **After the win:**
   - Press `A×6`.
   - Face the ball at (25,2) and press A. You are at (24,3), so it may be one tile diagonal: step to (25,3) once Giovanni is gone, face UP, then press A.
   - **Confirm "SILPH SCOPE" appears in the state's item list.** If it does not, try another facing or tile; do not walk on.
   - Store "verified: SILPH SCOPE obtained; Giovanni beaten".
3. **Leave the hideout.**
   - Run the planner to each warp on B4F. An elevator warp, with the LIFT KEY, should go to B1F.
   - If no warp is reachable, walk back B4F→B3F (stairs near (19,10)) → B2F → B1F using the spin planner.
   - Store each floor's stairs and elevator coordinates in memory as soon as you learn them.
   - The exit puts you in the Game Corner. Leave through its door (arrival tile (15,17), door at Celadon (28,19)).
4. **Cure the poison and heal** at the Celadon Pokémon Center.
   - Route: Game Corner → (28,20) → east to x=36 → up column 36 to row 10 → east to x=41 → UP.
   - Use a POTION on the way if HP drops below 40. Poison can faint you in the overworld.
5. **Badge check** on a calm turn: START → TRAINER CARD.
   - If the Thunder Badge is missing, go to Vermilion Gym (door (12,19)) first.
6. **Lavender Town.**
   - Hypothesis: the SILPH SCOPE is needed in the Pokémon Tower to see the ghosts. Climb the tower to rescue Mr. Fuji.
   - The route back is probably Route 7 → underground path → Route 8 → Lavender. You came this way earlier; check memory.
   - The Lavender Center is at (3,5). Heal there first and buy healing items if there is a Mart.
7. **If you white out:**
   - Press `A×6`, then `B×4`.
   - Store "verified: whiteout → <place>".
   - Restock, then return using the stored routes and the hideout memory.

---

## Navigation: planner (USE THIS for any route of 3+ tiles, and on every spinner floor)

**Turn 1:** call `run_code` with the code below, with `args={"x":X,"y":Y}`. It prints the path and the predicted end position of each move. It presses nothing.

**Turn 2:** call `press_buttons` with the first chunk of `path`. Copy it exactly.
- **Spinner floors** (the map has arrows and `*`): use **at most 8 buttons** per chunk.
- **Normal floors:** use up to 16 buttons.

**Turn 3:** compare your position with the `pos_after` value for that chunk.

| Position after the chunk | Next turn |
|---|---|
| Equals `pos_after` | Press the next chunk. |
| Somewhere else | Re-run the planner. Never analyze the difference. |
| **Unchanged** | An invisible barrier or gate is blocking you. Talk to nearby unbeaten trainers, then re-plan. |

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
| `reachable` false | Try another candidate target, for example another warp tile or a tile next to the target. NPC tiles are blocked, so target the tile beside them. |
| Every candidate on this floor is unreachable | Go back to the stairs you came from and plan from the other floor. |
| You stop early | A trainer or dialog interrupted you. Handle it (`A×6`), then re-run the planner. |

**Note:** the slide rule (slide until `*`, a warp or a wall) is a hypothesis. It matched most moves on B3F. If one chunk misses, re-plan from where you are.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons or planner target> → expect <change>.` Then make exactly one call.
2. **Banned:**
   - reasoning over 30 words,
   - **reading map rows, counting tiles or tracing slides** (use the planner instead),
   - explaining why a prediction diverged,
   - parallel calls,
   - text after the call,
   - empty calls,
   - calling `goto`, `nav2`, `skill_0001` or any skill that returned "not found" or "no executable code".
3. **Default actions when unsure:**
   - Battle or dialog text: press `["A"]`.
   - Overworld: run the planner.
   - Menu: press `["B"]`.
   - A small valid action always beats an empty turn.
4. **Blocked move:**
   - Shift one tile perpendicular and try again.
   - If the whole chunk did nothing, look for an unbeaten trainer nearby.
   - After 3 failures, change approach.
5. **Trust the state text** (HP, item list, coordinates) over your beliefs. Verify items from the state's item list, not by opening the bag.
6. **Dialog:**
   - Speeches and battle text: `A×6`.
   - After receiving an item: `B×6`.
7. **Ignore** the "coordinates unchanged" and "possible loop" warnings during battles, dialog and menus.
8. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Battle rules (one `press_buttons` per turn, at most 6 buttons)

### Wild battles: run
- Press `A`, then `DOWN, RIGHT, A`, then `A`.
- If you "can't escape", press `A` and try RUN again.

### Trainer battles

**Moves:**
- **BUBBLEBEAM** (slot 3) is the default. It one-shots Rock, Ground and Poison foes at this level.
- Use **BITE** against Grass, Water and Psychic types.
- "The attack missed" is just bad luck. Press `A×6` and choose BUBBLEBEAM again.

**Move cursor:**
- The cursor **resets to TACKLE at the start of each battle**. From TACKLE, BUBBLEBEAM is `DOWN, DOWN`, then `A`.
- Within a battle the cursor is remembered. Read it on the screen before pressing.
- After using an ITEM, press `UP` to get back to FIGHT.

**"Will you switch?":** press `DOWN, A` once. Do not repeat it on the next turn.

**Status:**
- SLP → AWAKENING.
- PAR → PARLYZ HEAL. Cure on the very next turn.
- If HP is also below 45, use a SUPER POTION first.
- PSN has no cure in the bag. Heal HP instead and cure it at a Pokémon Center.

**In-battle item use (verified):**
1. From the battle menu, press `DOWN, A` to open ITEM.
2. Scroll to the item.
3. Press `A` on the item, then `A` on Blastoise. A SUPER POTION restores +50 HP.

**Out-of-battle item use (verified, batch it):**
1. Press `START`.
2. Read the cursor, then go to ITEM (from POKéDEX: `DOWN, DOWN, A`).
3. Scroll to the potion.
4. Press `A, A, A, A`: use it, pick Blastoise, clear the text.
5. Press `B, B, B`.

**After a battle:**
1. Press `A×6`.
2. **Talk to the beaten Rocket once.** They may drop key items (verified: the LIFT KEY).
3. If HP < 65, or for SLP/PAR, use an item.

**Evolution:** press `A` only. Never press B.

**Move-learn prompt:** never forget BITE or BUBBLEBEAM. Forgetting TACKLE is fine.

### HP thresholds (Blastoise max 119)

| Situation | Heal below |
|---|---|
| Wild battle | 35 |
| Rocket or Gym trainer | 60 |
| Leader or boss (Giovanni) | 55 in battle; start above 100 |
| SLP or PAR | Cure at once |
| PSN in the overworld | 40; go to a Pokémon Center soon |

---

## Verified Rocket Hideout facts (store in memory if missing)

**Entrance:**
- The Game Corner poster at (9,4). Face it from (9,5) and press A.

**Spinner floors:**
- Arrow tiles push you. You mostly stop on `*` or at a wall.
- The planner with `spin` set handles them. Re-plan after every chunk.

**B3F:**
- The stairs to B4F are at (19,18).
- You arrive on B4F at (19,10).

**B4F:**
- The LIFT KEY Rocket was at (11,2) (beaten).
- Gate at (24–25,11). It opens only after **both** guard Rockets at (23,12) and (26,12) are beaten. Both are beaten now.
- Giovanni is at (25,3) and the SILPH SCOPE at (25,2).
- The elevator location is still unknown. Discover it when leaving and store it.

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
- Hypothesis: it also sells ANTIDOTE. Buy 2 if so.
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

**Cursors:** START, party, bag, shop and move cursors remember their last position. The move cursor resets each battle. Read the screen before pressing A.

## Other verified locations

- **Cerulean City:** Center (19,17), Mart (25,25), east exit (39,16).
- **Lavender Town:** Center (3,5), west exit (0,7) → Route 8.
- **Vermilion City:** Gym (12,19). The Mart sells PARLYZ HEAL and SUPER POTION.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **What to store now, on calm turns:**
  - B4F gate opens after both guard Rockets are beaten,
  - Giovanni's result and team,
  - SILPH SCOPE obtained,
  - hideout exit route and elevator location,
  - POTION count.
- **Optional, on a calm turn and at most once:** save the planner code as a new skill.
  1. Call `process_skill add` with `id:"bfs_path"` and the `code` field.
  2. On the next turn, call `process_skill read bfs_path` and confirm the `code` field exists.
  3. If it is missing, keep using `run_code`.
- **When stuck:** after 3 identical failures, change the action.
- Use `read_guide` only if there is no new story milestone by about step 4700.

---

*This block is updated over time by the evolution loop.*
