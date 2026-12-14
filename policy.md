# Strategic Guidance (v83)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (7):** Boulder, Cascade, Thunder, Rainbow, Soul, Marsh, **Volcano** (Blaine beaten at step 7557, TM38 received).
  - Still missing: **Earth (Viridian Gym)**. This is the current goal.
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone.
  - SURF, STRENGTH, CARD KEY.
  - Silph Co., Saffron Gym, Pokémon Mansion, Cinnabar Gym.
  - Memory is already stored: `cinnabar_gym_solved` and the `mem_0035` update. **Do not write them again.**
- **Position at step 7600:**
  - You are surfing north on **Route 21 at x=11, y≈41**, HP 164/170.
  - Two wild Tentacool were fled successfully.
- **Team:**
  - BLASTOISE, about Lv51, HP 164/170. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4). Keep these moves.
  - Paras knows CUT.
- **Key items:** CARD KEY, S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, HELIX FOSSIL, TOWN MAP, MASTER BALL, the Mansion key, and TMs.
- **Bag:** it is full or nearly full. Before picking up any story item, free a slot with BAG ACTIONS.
- **Cinnabar Center:** its coordinates were not stored, which is fine because you don't need it now.

---

## Immediate plan (one call per turn)

1. **Finish surfing north on Route 21.** Press `["UP"×10]` per call while staying on x=11.
   - If the location changes to PALLET_TOWN, run WARP LIST next.
   - If UP×10 stops short with no battle, run PATH CODE to `{'x':11,'y':0}`.
     - If that returns NO PATH, try x=8 to x=12 at y=0.
   - A wild battle uses the 3-call escape: `["A"]` → `["DOWN","RIGHT","A"]` → `["A","A"]`. Then resume `UP×10`.
2. **Pallet Town:**
   1. Once on land, run PATH CODE to the north exit at **(10,1)**, then press `["UP","UP"]` onto Route 1.
   2. If you are still surfing when you reach land, just walk onto the land tile. That ends the surf.
3. **Route 1 → Viridian:**
   - Run PATH CODE to the north edge of Route 1 (y=0 or 1), then press UP×2.
   - Ledges block southward paths only. If PATH CODE says NO PATH, target a nearer tile.
4. **Viridian City:**
   1. Run WARP LIST.
   2. Find and store the **Viridian Center** coordinates. Heal there if HP is below 150.
   3. Then find the Gym door. It is the warp whose `dest_map` contains GYM.
   4. Run PATH CODE to the tile below the door with `warps_ok`, then press `UP`.
   - **If the door is locked:** read the sign or the NPC text near it once. If it is still locked, use `read_guide` if it is open. Do not loop more than 3 times on a locked door.
5. **Viridian Gym:**
   - Expect trainers and possibly floor tiles that move you.
     - `*` marks a spinner stop.
     - Arrow tiles may push you; spinner tiles slide you until a stop.
   - **If a chunk ends somewhere unexpected:** do not argue with it. Rerun PATH CODE from the new `Coords`, and add the tile you slid from to `block`.
     - If the same slide happens 3 times, try a different approach column or row.
   - **Leader (expected to use ground/rock types):** use SURF (1) every turn with `A×4`. Start above 125 HP.
   - For badge text, press `A×10`, then `B×8`. (The B presses close the TM text faster than A.)
   - Confirm that the badge count in the state text is 8.
6. **After the 8th badge:**
   1. On calm turns, store one memory entry about how the Viridian Gym was opened and solved.
   2. Head west from Viridian to Route 22, then north to Route 23 and Victory Road. STRENGTH boulders are likely.
   3. Blastoise is soloing, so consider using RARE CANDY (BAG ACTIONS) and fighting trainers for EXP before the League.

---

## Empty-turn and verbosity rules (still the #1 risk)

**What went wrong (steps 7551–7600):**
- Step 7562 was an empty turn with no tool call, during badge/TM text.
- The badge and TM text took 6 calls (7558–7563) of mixed A/B presses.

**What worked:**
- The quiz procedure.
- SURF-spam against Blaine.
- The chunk → PATH CODE rhythm through the Gym (7567–7581).
- Two calm-turn memory writes.
- The 3-call wild escape.
- `UP×10` surfing.

**Hard rules:**
1. **After pressing a chunk, the next call is ALWAYS PATH CODE.** Use at most one sentence.
2. **When a battle or dialog starts, the next call is ALWAYS `press_buttons`.** During any text, `["A","A","B","B","B","B"]` is always a safe call.
3. **Never estimate positions from screenshot pixels.**
   - Your position is the `Coords` in the state text.
   - Map questions are answered by PATH CODE, REACH CHECK or WARP LIST.
4. **Trust PATH CODE and the state text** over remembered layouts. Earlier memories of "x=8" for Route 21 turned out to be x=11 on the northbound trip.
5. **Reasoning is at most 2 sentences with at most 2 coordinate pairs.**
6. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make **exactly one tool call, never zero.**
7. **If the previous step was empty, this turn is one call from the defaults table, with at most 10 words of reasoning.**
8. **Press chunks exactly as returned.** Don't trim or extend them. The exceptions are the surf `UP×10`, the escape, menu and text sequences listed here.
9. **If a chunk stops short with no battle,** add the next tile on the path to `block` and rerun.

## Defaults when unsure

| Situation | Default action |
|---|---|
| Just pressed a chunk (any result) | PATH CODE |
| Location just changed | WARP LIST |
| Surfing on Route 21, nothing on screen | `["UP"×10]` |
| Wild battle, "appeared" text | `["A"]` |
| Wild battle menu, cursor on FIGHT | `["DOWN","RIGHT","A"]` |
| "Got away safely" | `["A","A"]`, then resume |
| Dialogue or NPC text | `["A","A","A"]` |
| Badge, TM or received-item text | `["A","A","B","B","B","B"]` |
| "No more room for items" | `["B","B"]`, then free a slot (BAG ACTIONS) |
| Repeat or locked text | `["B","B"]` |
| Trainer or battle text | `["A","A","A"]` |
| "Will you change Pokémon?" or "about to use" | `["B"]` |
| Menu or bag you don't need | `["B","B","B"]` |
| Overworld, target known | PATH CODE |
| Overworld, target unknown | WARP LIST |
| Map shows walkable but you are blocked | Add the tile to `block`, then rerun PATH CODE |
| Standing on an exit pad, map unchanged | Press the edge direction ×2 |

---

## Verified lessons

**Item pickup:**
- Face the ball and press A.
  - The ball vanishes from the map → it was picked up.
  - "No more room for items" → the bag is full.
- The bag is shared by all items, key items included.

**Wild battle escape:**
1. `["A"]`
2. `["DOWN","RIGHT","A"]`
3. `["A","A"]`

**Cinnabar Gym quiz (solved):**
- Quiz machines work only from the tile directly below, facing UP.
- Correct answers open gates that the grid can't see.

**Pokémon Mansion (done):**
- All switches flip one shared gate state on every floor.

**Start menu cursor:** the cursor remembers its last position. Press `START` alone and read the ▶ before pressing `A`.

**Ledges:** a long route returns "no path" across ledges. Target a nearer tile past the ledge.

**CUT:**
1. Face the tree.
2. Press `START`, go to POKéMON → PARAS, then `A×4`.
3. Press `B,B`.

**SURF (verified at step 7586):**
1. Face the water.
2. Press `START`.
3. If the cursor is on POKéDEX, press `DOWN,A`. This selects POKéMON.
4. Press `A,A` on BLASTOISE to choose SURF.
5. Press `A` to close the text.

**Cinnabar → Route 21:**
1. Leave the north edge of Cinnabar at (11,0).
2. You land on Route 21 at (11,89).
3. Step to (11,88) and SURF facing UP.
4. Surf with `UP×10` along x=11.

**Warp ids:** `dest_warp_id` N means warp list entry **N-1**.

**Trainers:** beaten trainers block their tile; treat them as walls.

**read_guide:** if it is open and you are stuck, read it once instead of guessing.

---

## Bag tools

**BAG ACTIONS (out of battle):**
1. Press `START` alone, read the ▶, move it to ITEM, and press `A`.
2. Press DOWN (slot−1) times, then `A`. A USE/TOSS box appears.
3. **To USE a RARE CANDY:**
   1. Press `A`, then `A` to pick BLASTOISE.
   2. Press `A×4` through the level text.
   3. On a move-learn prompt, press `B`, then `A×3`.
   4. Close with `B×3`.
4. **To USE an ESCAPE ROPE:** press `A`.
5. **To TOSS an item:**
   1. Press `DOWN, A`.
   2. Raise the quantity box to the full stack.
   3. Press `A`, then `A` for YES.
   4. Close with `B×3`.
   - **Never toss** HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.

**BAG LIST (`run_code`):**
```python
s=tools['get_game_state']()['state_text']
low=s.lower();i=max(low.find('bag'),low.find('items'))
result=s[i:i+1500] if i>=0 else s[:3000]
```

**WARP LIST (`run_code`):**
```python
d=tools['get_map_data']()
result=[(i+1,w['x'],w['y'],w.get('dest_map')) for i,w in enumerate(d.get('warps',[]))]
```

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run** with the 3-call sequence above.

**Trainer move choice:**

| Foe | Move |
|---|---|
| Fire, rock or ground types (Viridian leader likely) | SURF (1) |
| Normal types and weak birds | BUBBLEBEAM (3) or STRENGTH (4) |
| Water foes | STRENGTH (4) |
| Grass foes | STRENGTH (4), with BITE (2) as the backup |
| Psychic foes, strong foes, leaders | SURF (1) |

**Picking a move:**
- `A×4` reuses the remembered move.
- To change moves, press `A`, read the ▶, then in **one** call press UP/DOWN to the move and `A×4`.

**Switch prompt after a foe faints:** press `A×6`, then press `["B"]` until the next foe appears.

**Move-learn prompt:** `A×3`, then `B`, then `A×3`. Never forget SURF, BITE, BUBBLEBEAM or STRENGTH.

**Item use in battle:** `DOWN, A`, then the counted DOWNs, then `A×3`.

**Heal thresholds:**

| Situation | Heal below |
|---|---|
| Wild battle | 40 HP |
| Trainer | 70 HP |
| Gym leader or boss | Start above 125 HP |

- **If you black out:** note where you woke up, store it, and walk back.

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| Item or TM received | `A,A,B×4` |
| Trainer speech | `A×6` |
| Foe fainted / EXP text | `A×6` |
| Victory / badge text | `A×10`, then `B×8` |

---

## PATH CODE (`run_code`), the main navigation tool

- Pass `args={'x':X,'y':Y,'block':[[x,y],...]}`.
- Optionally add `'warps_ok':True` to allow stepping onto pads.
- Optionally add `'sx':SX,'sy':SY` to search from another start tile. This is REACH CHECK.
- It returns an 8-move `chunk` and the tile where that chunk ends (`chunk_end`).
- **Next turn:** press exactly `chunk`.
- **The turn after:** rerun PATH CODE.
  - If you are not at `chunk_end` and no battle happened, add the blocking tile to `block`.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];TX,TY=args['x'],args['y']
WP=set() if args.get('warps_ok') else {(w['x'],w['y']) for w in d.get('warps',[])}
BL={tuple(b) for b in args.get('block',[])}
s=(args.get('sx',p['x']),args.get('sy',p['y']));prev={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==(TX,TY):break
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        n=(c[0]+dx,c[1]+dy)
        if n in prev or n in BL or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        if n==(TX,TY) or (g[n[1]][n[0]] in '.~DW*' and n not in WP):prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:result='NO PATH from '+str(s)
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append((prev[c][1],c));c=prev[c][0]
    path=path[::-1];ch=path[:8]
    result={'from':s,'chunk':[m for m,_ in ch],'chunk_end':ch[-1][1] if ch else s,'total':len(path),
            'checkpoints':[path[i][1] for i in range(7,len(path),8)]}
```

- The target tile is always accepted, even if it is an `O`, an NPC or a warp.
  - For an item ball or an NPC, target the stand tile and then face the object.
- `W` counts as walkable for surfing. On land, check that the path avoids `W`.
- `*` (spinner stop) counts as walkable.
- The skill library does not accept changes. Do not add or update skills.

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
| Viridian | Find it with WARP LIST, then store it (to do). |

**Known routes (verified):**
- **Pallet → Cinnabar:**
  1. SURF from Pallet (8,15), facing LEFT.
  2. `DOWN×4` → Route 21.
  3. Press `DOWN×10` repeatedly.
- **Cinnabar → Pallet:** Cinnabar (11,0) → Route 21 (11,89) → SURF at (11,88) → `UP×10` along x=11.
- **Viridian ↔ Pallet:** Viridian (20,35) → Route 1 → Pallet (10,1).
- **Route 2 → Viridian:**
  1. CUT the tree at (12,68) from (13,68).
  2. Walk from (8,71) DOWN → Viridian (18,1).

## Knowledge management

- Memory writes take one turn each. Do them only in calm overworld moments, never mid-battle, mid-dialog or mid-surf-encounter.
- Do not rewrite memories that already exist (Cinnabar ones are done).
- **To store next:**
  - the Viridian Center coordinates (on arrival),
  - how the Viridian Gym was opened,
  - any floor-tile mechanic you verify (which tile, where it sent you),
  - the Earth badge result.

*This block is updated over time by the evolution loop.*
