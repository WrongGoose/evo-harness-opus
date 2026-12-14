# Strategic Guidance (v50)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **never verified**.
  - Rainbow: Erika beaten at ~3750.
- **Rocket Hideout:** Giovanni was beaten around step 4050.
- **SILPH SCOPE is held.** Ghosts in the Tower show up as "GASTLY".
- **Rival:** beaten on Pokémon Tower 2F, around step 4150.
- **Team:**
  - **BLASTOISE Lv40+**, max HP **126**.
  - Moves, verified by cursor use at steps 4271 and 4290:
    1. TACKLE
    2. BITE
    3. BUBBLEBEAM
    4. WATER GUN
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01 CUT, TM01, TM21, LIFT KEY, SILPH SCOPE.
- **Healing items:** a few POTIONs, about 2 SUPER POTIONs, PARLYZ HEAL ×3, AWAKENING ×2. The state's item list is the truth.
- **Step 4300:**
  - Position: **Pokémon Tower 7F** at (10,7), HP 93/126.
  - Three Rocket grunts are beaten: at (10,11), (10,9) and (10,7). The third battle's EXP text was still showing.
- **Current milestone:** finish 7F, talk to Mr. Fuji (expected further UP the column, around x=10, y≈3–4), and get a new key item (hypothesis: POKé FLUTE).

---

## What worked in steps 4201–4300 (keep doing it)

- **Reached 7F and beat three Rocket trainers with no damage problems.** HP stayed at 93–99.
- **BUBBLEBEAM one-shots** Golbat, Koffing and Zubat.
- **BITE crits Drowzee.**
- **WATER GUN** handles Normal types (Rattata, Raticate).
- **Move cursor memory works within a battle.**
  - From BUBBLEBEAM: `UP` gives BITE, `DOWN` gives WATER GUN.
- **`DOWN, A` at "Will RED change POKéMON?" = NO.** This was used reliably.
- **Walking UP along the x=10 column on 7F** triggers each Rocket in turn. This is the right route.

## What wasted steps (fix these)

1. **Each 2-Pokémon trainer battle took about 18 turns.** Most of those turns were `A×3` on pure text.
   - Use the bigger text batches in the "Text batching" table below.
   - The biggest saving is **after "RED defeated ROCKET"**. Nothing but text remains there, so press `A×8` in one turn instead of 4–5 turns of `A×3`.
2. **Between foes, 3 turns were spent going "about to use X" → prompt → `DOWN, A`.**
   - Instead, press `A, A, DOWN, A` in one turn when "about to use" is on screen.
   - If you end up on the party screen, press `B` once.
3. **There was still an empty or malformed turn at 4262, at a battle transition.**
   - When the screen is mid-transition or unclear, just press `["A"]`.
   - Never send a call without the `buttons` array.

---

## Text batching (one turn each)

| Screen shows | Press | Why it is safe |
|---|---|---|
| Trainer pre-battle speech | `A×6` | Speech ends in the battle intro. Extra A's are harmless. |
| "X wants to fight" / "Go! BLASTOISE!" | `A, A` | Stop before the menu so you can pick the move. |
| Foe fainted / EXP text | `A×3` | A level-up or a move-learn prompt might follow. |
| "about to use X" | `A, A, DOWN, A` | Answers NO to the switch prompt. |
| **"RED defeated …" / prize money / post-battle speech** | **`A×8`** | Only text remains. |
| NPC or story speech (Fuji) | `A×8` | Then `B×4` if an item was received. |

**Move-learn prompt** ("Try to learn…?" / "forget"):
- Read it carefully.
- Never forget BITE or BUBBLEBEAM.
- Forgetting TACKLE is fine.

---

## Plan from here

1. **Finish the current battle:** press `A×3`, then `A×8` once "defeated" is shown.
2. **7F onward:**
   1. Run the planner toward Mr. Fuji, or walk `UP` along x=10. Use the `objects` list for his position.
   2. If another Rocket spots you, battle him using the table above.
   3. Face Fuji and press `A×8`.
3. **Expect to be warped to Fuji's house in Lavender.**
   - Talk to Fuji there and press `A×8`.
   - **Check the item list for a new key item (POKé FLUTE?).**
   - Store it as "verified: got <item> from Fuji at step N".
   - If nothing is new, talk to everyone in the house.
4. **After Fuji:**
   - On a calm turn, check badges: START → TRAINER CARD.
   - If the Thunder Badge is missing, go to the Vermilion Gym at (12,19). You will need CUT for the tree.
   - Otherwise, a POKé FLUTE probably wakes the sleeping Pokémon blocking a route (hypothesis).
     - Find an NPC or blocker you could not pass before.
     - Stand next to it, then use the flute: START → ITEM → POKé FLUTE.
   - Use `read_guide` only if there is no milestone by about step 4950.
5. **Healing:** the 5F purified zone at (11,9) heals fully. The other option is the Lavender Center at (3,5).
6. **If you white out:**
   - Press `A×6`, then `B×4`.
   - Store "verified: whiteout → <place>".
   - Heal, then return.

---

## Navigation: planner (USE THIS for any route of 3+ tiles)

**Turn 1:** call `run_code` with the code below, with `args={"x":X,"y":Y}`. It prints the path and the predicted end positions. It presses nothing.

**Turn 2:** call `press_buttons` with the first chunk of `path`. Copy it exactly.
- Normal floors: up to 16 buttons.
- Spinner floors: at most 8.
- End the chunk right after a ledge move.

**Turn 3:** compare your position with `pos_after[chunk_len-1]`.

| Position after the chunk | Next turn |
|---|---|
| Matches | Press the next chunk. |
| Different | Re-run the planner. No analysis. |
| Unchanged | A barrier or trainer is blocking you. Talk to nearby NPCs, then re-plan. |
| Stopped early, with dialog | A trainer spotted you. Use the text batching table, battle, then re-plan. |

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
if p is None:
    names={(o['x'],o['y']):str(o.get('name',o.get('sprite','?'))) for o in d.get('objects',[]) if 'x' in o and 'y' in o}
    cands=set(objs)|{(x,y) for y in range(H) for x in range(len(g[y])) if g[y][x] in 'ON'}
    bl=[]
    for (ox,oy) in cands:
        for b,(dx,dy) in M.items():
            st=(ox-dx,oy-dy)
            if st in prev:
                bl.append({'obj':(ox,oy),'name':names.get((ox,oy),tile(ox,oy)),'stand':st,'face':b}); break
    result['blockers']=bl
print(result)
```

**When `reachable` is false:**
1. Look at `blockers`. Each entry gives a reachable object, its `stand` tile and the `face` direction.
2. **Item balls:**
   1. Plan to `stand`.
   2. Press `face`, then `A`.
   3. Press `B×4`.
   4. Check the item list.
   5. Re-plan.
3. **Unbeaten trainers or NPCs:** talk to them.
4. **Never trace rows by hand.**

**To talk to an NPC** (for example Fuji), plan to the tile next to them, press the direction that faces them, then press `A×8`.

The "Same location as 2 steps ago" and "coordinates unchanged" warnings during `run_code`, battles, dialog and menus are expected. Ignore them.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons or planner target> → expect <change>.` Then make exactly **one** call, always with a non-empty `buttons` array or `args`.
2. **Banned:**
   - reasoning over 30 words,
   - reading map rows or counting tiles,
   - explaining why a prediction diverged,
   - parallel calls,
   - text after the call,
   - empty or malformed calls,
   - calling `goto`, `nav2`, `skill_0001` or any skill that returned "not found".
3. **Defaults when unsure:**
   - Battle, dialog or a transition screen: `["A"]`.
   - Overworld: the planner.
   - Menu: `["B"]`.
4. **Blocked move:**
   - Shift one tile perpendicular and try again.
   - After 3 failures, change approach.
5. **Trust the state text** (HP, item list, coordinates) over your beliefs.
6. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Battle rules (one `press_buttons` per turn, at most 8 buttons)

### Wild battles: run
- Press `A`, then `DOWN, RIGHT, A`, then `A`.
- If you "can't escape", press `A` and try RUN again.

### Trainer battles: moves

| Foe type | Move | Inputs from a fresh battle (cursor on TACKLE) |
|---|---|---|
| Ghost (Gastly, Haunter, ghost Marowak) | **BUBBLEBEAM** only. TACKLE does nothing to Ghosts (verified). | `A, DOWN, DOWN, A` |
| Rock, Ground, Fire, Poison, Flying/Poison (Zubat, Golbat, Koffing) | **BUBBLEBEAM** | `A, DOWN, DOWN, A` |
| Psychic (Drowzee, Hypno), Grass, Water | **BITE** | `A, DOWN, A` |
| Normal (Rattata, Raticate) | **WATER GUN** or BUBBLEBEAM | `A, DOWN, DOWN, DOWN, A` |

- **Within a battle the cursor is remembered.** Read it from the last move used before pressing.
  - From BUBBLEBEAM: `UP` gives BITE, `DOWN` gives WATER GUN.
- **Choose a move only when the FIGHT/PKMN/ITEM/RUN menu is on screen.** Never put move inputs after text-advance A's in the same press.
- "Missed" is just bad luck. Use the same move again.

### Status
- SLP → AWAKENING.
- PAR → PARLYZ HEAL, on the very next turn.
- PSN → cure at a Pokémon Center.

### Item use (verified)

**In battle:**
1. Press `DOWN, A` to open ITEM.
2. Scroll to the item.
3. Press `A` on the item, then `A` on Blastoise.
4. Afterwards, press `UP` to get back to FIGHT.

**Out of battle:**
1. Press `START`.
2. Go to ITEM.
3. Scroll to the potion.
4. Press `A, A, A, A`.
5. Press `B, B, B`.

**After a battle:** if HP < 65, or for SLP/PAR, use an item.

### HP thresholds (max 126)

| Situation | Heal below |
|---|---|
| Wild battle | 35 |
| Trainer | 60 |
| Boss | 55 in battle; start above 100 |

---

## Verified locations and routes

**Celadon → Lavender:**
1. Celadon east edge (row 10) → Route 7 (0,2).
2. Gate → stairs (4,4) → Underground Path.
3. Walk along row 4, then row 2, to (47,2).
4. Route 8 building: walk DOWN to the exit.
5. Route 8 (13,4) → east edge at row 8 → Lavender (0,8).

**Lavender Town:**
- Center (3,5).
- West exit (0,7–8).
- Tower door: walk UP from (14,6).

**Pokémon Tower stairs:**

| Floor | Stairs |
|---|---|
| 1F | Up at (18,9) |
| 3F | Up at (18,9) |
| 4F | Up at (3,9), reached from (4,11) by `UP, LEFT, UP` |
| 5F | Up at (18,9). Heal tile at (11,9). |
| 6F | Up at (9,16) |
| 7F | Rockets stand along the x=10 column. Fuji is beyond them. |

**Celadon:**
- Center (41,9).
- Game Corner (28,19).
- Mart 2F clerk: stand at (5,5), face UP. SUPER POTION ¥700.

**Rocket Hideout:** entrance is the poster at (9,4), faced from (9,5).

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

**Cursors:** START, party, bag and shop cursors remember their last position.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store on calm turns** (overworld, no dialog), at most one memory call per turn:
  - the Blastoise moveset and slot order,
  - the text batching table,
  - the Tower stairs table,
  - "Ghosts immune to Normal",
  - Fuji's reward,
  - where the new key item gets used.
- **When stuck:** after 3 identical failures, change the action.

---

*This block is updated over time by the evolution loop.*
