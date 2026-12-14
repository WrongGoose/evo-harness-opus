# Strategic Guidance (v48)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **never verified**.
  - Rainbow: Erika beaten at ~3750.
- **Rocket Hideout (steps 4000–4050, inferred):**
  - You beat Giovanni and healed at the Celadon Pokémon Center. HP was 119/119 at step 4051, and the poison was gone.
  - **The SILPH SCOPE is not yet confirmed.** Check the state's item list on the next calm turn.
  - If it is missing, record that in memory and go back to Hideout B4F (25,2).
- **Team:**
  - **BLASTOISE**, about Lv39 after the level-up at step 4085. Max HP is **123**.
  - Moves: TACKLE (slot 1), BITE (slot 2), BUBBLEBEAM (slot 3), plus one more.
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01 CUT, TM01, TM21, LIFT KEY, and SILPH SCOPE (needs verifying).
- **Healing items:** POTION ×5 or fewer, about 2 SUPER POTIONs, PARLYZ HEAL ×3, AWAKENING ×2. The state's item list is the truth.
- **Step 4100:** Pokémon Tower 2F at (15,5), in the **rival battle**.
  - His Pidgeotto, Gyarados and Growlithe have fainted. Blastoise has 102/123 HP.
  - Hypothesis for what is left: Kadabra, then Ivysaur. Use **BITE on both**. BUBBLEBEAM is weak against Grass.
- **Current milestone:** finish the rival battle, then climb the Pokémon Tower to rescue Mr. Fuji at the top.

---

## What worked in steps 4051–4100 (keep doing it)

- **Planner chunks gave clean travel all the way.** The route was Celadon → Route 7 → Underground Path → Route 8 → Lavender → Tower 2F, about 25 turns in total.
- **Proven route, Celadon → Lavender:**
  1. Celadon east edge (row 10) → Route 7 (0,2).
  2. Gate building → stairs (4,4) → Underground Path West–East.
  3. Walk along row 4, then row 2, to the exit at (47,2).
  4. Route 8 building: walk DOWN to the exit.
  5. Route 8 (13,4) → east edge at row 8 → Lavender (0,8).
  6. Lavender: UP×2, then RIGHT×14 along row 6 to (14,6), then UP into the Tower.
  - **Store this in memory if it is not stored yet.**
- **Tower stairs:** the 1F→2F stairs are at (18,9). On 2F, the stairs to 3F are near (3,9). That is a hypothesis from the map; verify it.
- **Battle choices were good.** BUBBLEBEAM one-shot Growlithe. BITE was used on Gyarados. Reading the move cursor on screen worked.

## What wasted steps (fix these)

1. **Three empty or malformed turns (4065, 4076, 4091).** Every turn must contain exactly one real tool call.
   - Unsure in battle: `["A"]`.
   - Unsure in the overworld: run the planner.
2. **Map-reading turns on Route 8 (4063–4064).** You traced rows by hand after the position missed the prediction. **Never do this.** Re-run the planner straight away.
3. **The planner missed its prediction at a ledge.**
   - **Rule:** on normal maps, **end each chunk right after any ledge move** (the `↓`, `←` or `→` tiles). Then compare positions and re-plan.
   - Ledges may move you 2 tiles, which the planner does not model.
4. **Battle text advanced one `A` at a time (4082, 4086, 4087, 4096, 4097).**
   - Single A presses were used to avoid saying YES to "Will you switch?".
   - **Hypothesis to test once:** in Gen 1, `B` also advances text and picks **NO** at a YES/NO prompt. After a foe faints, press `B×5`. Expect the battle menu against the next foe, with no party screen.
   - If this is verified, store it and use `B×5` after every faint.
   - If the party screen opens, press `B` once to return.

---

## Plan from here

1. **Finish the rival battle.**
   - Text showing: `A×6`, or `B×5` after a faint.
   - Kadabra or Ivysaur: **BITE**, which is FIGHT and then the slot 2 cursor. Read the cursor first.
   - Any other species: BUBBLEBEAM.
   - Heal with a SUPER POTION below 60 HP.
   - After the win, press `A×6` and store "verified: rival Tower 2F beaten, his team was …".
2. **Verify the SILPH SCOPE** in the item list, then store the result.
3. **Climb the Tower.** For each floor:
   1. Run the planner to the next stairs warp. Pick the warp whose `dest_map` is the floor above.
   2. **Store the stairs coordinates in memory** for each floor.
4. **Ghosts (hypothesis):**
   - With the SILPH SCOPE, ghosts become identifiable (likely Gastly or Haunter).
   - **Normal moves (TACKLE, and probably BITE in Gen 1) may do nothing to Ghosts.** Use **BUBBLEBEAM**.
   - Wild ghosts: RUN.
   - Channelers are trainers: fight them with BUBBLEBEAM.
   - If "It doesn't affect" appears, store it as verified.
5. **Healing:**
   - Hypothesis: a floor in the middle of the Tower has a purified zone that heals you. Step on it and watch for HP going back to full.
   - Otherwise go back to the Lavender Center at (3,5) if HP drops below 50 and you have no SUPER POTION.
6. **Top floors:**
   - Expect a special ghost blocking the path, then Rocket grunts, then Mr. Fuji.
   - Talk to everyone, press `A×6`, and watch the item list for new key items (hypothesis: a POKé FLUTE).
   - Store each result.
7. **Badge check** on a calm turn: START → TRAINER CARD. If the Thunder Badge is missing, Vermilion Gym (12,19) is a later target.
8. **If you white out:**
   - Press `A×6`, then `B×4`.
   - Store "verified: whiteout → <place>".
   - Heal, then return using the stored routes.

---

## Navigation: planner (USE THIS for any route of 3+ tiles)

**Turn 1:** call `run_code` with the code below, with `args={"x":X,"y":Y}`. It prints the path and the predicted end position of each move. It presses nothing.

**Turn 2:** call `press_buttons` with the first chunk of `path`. Copy it exactly.
- Normal floors: up to 16 buttons.
- Spinner floors: at most 8.
- **End the chunk right after a ledge move.**

**Turn 3:** compare your position with `pos_after[chunk_len-1]`.

| Position after the chunk | Next turn |
|---|---|
| Matches | Press the next chunk. |
| Different | Re-run the planner. No analysis. |
| Unchanged | A barrier, gate or trainer is blocking you. Talk to nearby unbeaten trainers or NPCs, then re-plan. |
| Stopped early, with dialog | A trainer spotted you. Press `A×6`, battle, then re-plan. |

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

**When `reachable` is false:**
- Try another candidate, such as another warp or a tile next to the target. NPC tiles are blocked.
- If every candidate fails, go back to the stairs you came from.

**Warnings:** the "Same location as 2 steps ago" warning after a `run_code` turn is expected. Ignore it.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons or planner target> → expect <change>.` Then make exactly **one** call.
2. **Banned:**
   - reasoning over 30 words,
   - reading map rows or counting tiles,
   - explaining why a prediction diverged,
   - parallel calls,
   - text after the call,
   - **empty or malformed calls**,
   - calling `goto`, `nav2`, `skill_0001` or any skill that returned "not found".
3. **Defaults when unsure:**
   - Battle or dialog: `["A"]`.
   - Overworld: the planner.
   - Menu: `["B"]`.
4. **Blocked move:**
   - Shift one tile perpendicular and try again.
   - If the whole chunk did nothing, look for an unbeaten trainer nearby.
   - After 3 failures, change approach.
5. **Trust the state text** (HP, item list, coordinates) over your beliefs.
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

| Foe | Move |
|---|---|
| Rock, Ground, Fire or Poison | **BUBBLEBEAM** (slot 3). Also the default for anything else. |
| Ghost | **BUBBLEBEAM** only. Never use Normal moves. |
| Grass, Water or Psychic | **BITE** (slot 2) |

- "Missed" is just bad luck. Press `A×6` and use the same move again.

**Move cursor:**
- The cursor resets to TACKLE at the start of each battle. From TACKLE: BITE is `DOWN, A`; BUBBLEBEAM is `DOWN, DOWN, A`.
- Within a battle the cursor is remembered. Read it on screen before pressing.
- After using an ITEM, press `UP` to get back to FIGHT.

**After a foe faints:**
- Press `B×5`. This is a hypothesis: B should advance text and answer NO to "Will you switch?". Test it once, then store the result.
- If you are at the switch prompt itself, press `DOWN, A`.

**Status:**
- SLP → AWAKENING.
- PAR → PARLYZ HEAL. Cure on the very next turn.
- PSN: heal HP and cure it at a Pokémon Center.

**In-battle item use (verified):**
1. Press `DOWN, A` to open ITEM.
2. Scroll to the item.
3. Press `A` on the item, then `A` on Blastoise.

**Out-of-battle item use (verified):**
1. Press `START`.
2. Go to ITEM.
3. Scroll to the potion.
4. Press `A, A, A, A`.
5. Press `B, B, B`.
- This takes about 4 turns.

**After a battle:**
1. Press `A×6`.
2. If HP < 65, or for SLP/PAR, use an item.

**Evolution:** press `A` only.

**Move-learn prompt:** never forget BITE or BUBBLEBEAM. Forgetting TACKLE is fine.

### HP thresholds (max 123)

| Situation | Heal below |
|---|---|
| Wild battle | 35 |
| Trainer or rival | 60 |
| Boss | 55 in battle; start above 100 |

---

## Verified locations and routes

**Lavender Town:**
- Center (3,5).
- West exit (0,7–8) → Route 8.
- Tower door is UP from (14,6).

**Pokémon Tower:**
- 1F: you arrive at (10,17). Stairs up at (18,9).
- 2F: the rival was at (14,5). Stairs up near (3,9) (needs verifying).

**Celadon:**
- **Doors:**
  - Pokémon Center door (41,9). You exit to (41,10).
  - Game Corner door (28,19). Enter with UP from (28,20).
  - The east edge at row 10 leads to Route 7.
- **Mart 2F clerk:** stand at (5,5), face UP, press A.
  - SUPER POTION ¥700.
  - PARLYZ HEAL and AWAKENING ¥200 each.
- **Trees regrow** when the map reloads.

**Rocket Hideout:**
- Entrance: the poster at (9,4), faced from (9,5).
- B3F stairs (19,18) lead to B4F (19,10).
- The B4F gate opens only after both guard Rockets are beaten.

**Other cities:**
- **Cerulean City:** Center (19,17), Mart (25,25).
- **Vermilion City:** Gym (12,19).

## Verified procedures

**Pokémon Center:**
1. Press `UP×4` from the door.
2. Press `A×8`.
3. Press `B×4`.
4. Press `DOWN×5` to leave.

**CUT:**
1. Face the tree and press `START`.
2. Go to POKéMON, then PARAS, then press `A, A`.
3. Press `A×3` to clear the text.

**Cursors:** START, party, bag and shop cursors remember their last position. Read the screen before pressing.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **What to store now, on calm turns:**
  - the Celadon→Lavender route,
  - the Tower stairs on each floor,
  - the rival's team,
  - whether the SILPH SCOPE is held,
  - the result of the B-at-switch-prompt test,
  - any Ghost immunity you observe.
- **Optional, at most once:** save the planner as a skill.
  1. Call `process_skill add` with `id:"bfs_path"` and the code.
  2. On the next turn, read it back and confirm the `code` field exists.
  3. If it is missing, keep using `run_code`.
- **When stuck:** after 3 identical failures, change the action.
- Use `read_guide` only if there is no new milestone by about step 4800.

---

*This block is updated over time by the evolution loop.*
