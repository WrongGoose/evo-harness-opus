# Strategic Guidance (v82)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (6):** Boulder, Cascade, Thunder, Rainbow, Soul, Marsh.
  - Still missing: **Volcano (Cinnabar, in progress now)** and **Earth (Viridian)**.
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone.
  - SURF, STRENGTH, CARD KEY.
  - Silph Co. (MASTER BALL), Saffron Gym.
  - Pokémon Mansion: the key was taken at step 7175, and you escaped the Mansion.
  - **You entered the Cinnabar Gym. The door opened, which proves you have the key.**
- **Cinnabar Gym progress (steps 7451–7500):**
  - Three quizzes were answered correctly:
    - The machine above (10,2).
    - Machine (9,7), used from (9,8) facing UP.
    - Machine (9,13), used from (9,14) facing UP.
  - Each correct answer opened the next gate. No trainer fights happened.
  - At step 7500 you were at **(4,15)** with HP 161/161.
    - A trainer stands at (3,14).
    - The next quiz machine is believed to be at **(1,13)**, used from **(1,14)** facing UP.
  - **Blaine** is at (3,3). Fight him from (3,4) facing UP.
- **Team:**
  - BLASTOISE, about Lv50, HP 161. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4). Keep these moves.
  - Paras knows CUT.
- **Key items:** CARD KEY, S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, HELIX FOSSIL, TOWN MAP, MASTER BALL, the Mansion key, and TMs.
- **Bag:** it is full. Before picking up any story item, free a slot with BAG ACTIONS.

---

## Immediate plan (one call per turn)

1. **Next Cinnabar Gym quiz:**
   1. Run PATH CODE with `args={'x':1,'y':14,'block':[[3,14]]}` and press the chunk.
   2. On (1,14), press `["UP","A"]`.
   3. Then follow the **QUIZ PROCEDURE** below.
2. **After each quiz, run PATH CODE to Blaine with `args={'x':3,'y':4}`.**
   - If the chunk stops short with no battle, a gate is closed.
   - In that case, find the nearest quiz machine you have not used. Stand **directly below** it, then press `["UP","A"]`.
   - If you can't tell where the machine is, take the facing tile of the stop point and target the machine one row up from the stand tile.
3. **Blaine (fire types):**
   - Use SURF (1) every turn with `A×4`.
   - Start the fight above 125 HP.
   - For badge text, press `A×10`, then `A×6,B×4`.
   - Confirm that the badge count in the state text is 7.
4. **First calm turn after the badge:** store one memory entry with these points:
   - "Cinnabar Gym solved."
   - "Quiz machines work only from below facing UP."
   - "Correct answers open gates, and gates are invisible to the grid."
   - "Blaine beaten with SURF."
   - "Badge 7."
   - Also update `mem_0035` with: "Mansion done. Switches flip one global state; exit route B1F (23,22) → 1F (21,24) → (21,18) → (25,18) → (26,27)."
   - Do these as two separate calm turns.
5. **Leave the Gym and find the Center:**
   - Run WARP LIST when the location shows CINNABAR_ISLAND.
   - Heal if needed: call 1 `UP×4, A×8`, then call 2 `A×5, B×5`.
   - Store the Center coordinates.
6. **Earth badge:**
   1. Surf north from Cinnabar along x=8 with `UP×10` repeatedly → Route 21 → Pallet.
   2. Take Route 1 north to Viridian.
   3. Test the Viridian Gym door.
   - If the door is locked, read signs and NPCs, or use `read_guide` if it is open.

---

## QUIZ PROCEDURE (verified 3 times, steps 7451–7496)

The quiz costs about 12 calls with single `A` presses. Batch the presses instead.

1. **Activate the machine.** Stand on the tile **directly below** it and press `["UP","A"]`.
   - Facing it from the side does NOTHING (verified at step 7465).
2. **Intro text** ("POKéMON Quiz!", "Get it wrong", "conserve your POKéMON", "Here we go!"): press `["A","A","A"]` per call.
   - Stop batching as soon as the screen shows a **question** or a YES/NO box.
   - Never press A while a YES/NO box is visible, because that answers YES.
3. **Question text visible but no YES/NO box yet:** press `["A"]` once.
4. **YES/NO box:** read the question and decide the true answer.
   - YES → `["A"]`.
   - NO → `["DOWN","A"]`.
5. **"Correct!" / "Go on through!" text:** press `["A","A","A"]`, then `["B"]` if text remains.
6. **Next call:** PATH CODE toward Blaine (3,4).
- A wrong answer only starts a trainer fight. Use SURF (1), and after the battle run PATH CODE again.

---

## Empty-turn and verbosity rules (still the #1 risk)

**What went wrong (steps 7451–7500):**
- Steps 7461 and 7482 were empty turns with no valid call.
- Steps 7463, 7480, 7499 and 7500 spent paragraphs converting screenshot pixels to tiles and guessing gate positions by eye.
- The intro text was advanced one `A` at a time, which cost about 25 wasted calls.

**What worked:**
- The ANALYZE/PLAN format.
- The chunk → PATH CODE rhythm.
- Reading the quiz question and answering it correctly.
- Switching to stand below the machine and face UP when side-facing failed.

**Hard rules:**
1. **After pressing a chunk, the next call is ALWAYS PATH CODE.** Use at most one sentence.
2. **When a battle or dialog starts, the next call is ALWAYS `press_buttons`.**
3. **Never estimate positions from screenshot pixels.**
   - Your position is the `Coords` in the state text.
   - Map questions are answered by PATH CODE or REACH CHECK, never by reading rows.
4. **Trust PATH CODE and the state text.** Don't recall the original game's layout.
5. **Reasoning is at most 2 sentences with at most 2 coordinate pairs.** Don't reason about gate states. Test by walking.
6. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make **exactly one tool call, never zero.**
7. **If the previous step was empty, this turn is one call from the defaults table, with at most 10 words of reasoning.**
8. **Only press `chunk`s from PATH CODE.** The exceptions are the quiz, switch, facing, exit-edge and menu sequences listed here.
9. **Gates are invisible to code.** If a chunk stops short with no battle, add the next tile on the path and its gate partner to `block`, or solve the nearby quiz first.

## Defaults when unsure

| Situation | Default action |
|---|---|
| Just pressed a chunk (any result) | PATH CODE |
| Location just changed | WARP LIST |
| Quiz intro text | `["A","A","A"]` |
| Quiz YES/NO box | Answer: `["A"]` = YES, `["DOWN","A"]` = NO |
| Standing below a quiz machine | `["UP","A"]` |
| Wild battle, "appeared" text | `["A"]` |
| Wild battle menu, cursor on FIGHT | `["DOWN","RIGHT","A"]` |
| "Got away safely" | `["A","A"]`, then PATH CODE next turn |
| Dialogue or NPC text | `["A","A","A"]` |
| "No more room for items" | `["B","B"]`, then free a slot (BAG ACTIONS) |
| Repeat or locked text | `["B","B"]` |
| Trainer or battle text | `["A","A","A"]` |
| "Will you change Pokémon?" or "about to use" | `["B"]` |
| Menu or bag you don't need | `["B","B","B"]` |
| Overworld, target known | PATH CODE |
| Overworld, target unknown | WARP LIST |
| Map shows walkable but you are blocked | Add the tile and its partner to `block`, then rerun PATH CODE |
| Standing on an exit pad, map unchanged | `["DOWN","DOWN"]` (or the edge direction ×2) |

---

## Verified lessons

**Item pickup:**
- After pressing A while facing a ball:
  - The ball vanishes from the map → it was picked up.
  - The ball stays and you see "No more room for items" → the bag is full.
- The bag is shared by all items, key items included.

**Wild battle escape:**
1. `["A"]`
2. `["DOWN","RIGHT","A"]`
3. `["A","A"]`
4. Then rerun PATH CODE.

**Cinnabar Gym:**
- Quiz machines work only from below, facing UP.
- A correct answer opens a gate, and the grid still shows the gate tile as `.`.
- Blaine is at (3,3).

**Pokémon Mansion (done):**
- All switches flip one shared gate state on every floor.
- Exit route: B1F stairs (23,22) → 1F (21,24) → (21,18) → (25,18) → exit (26,27) + DOWN.

**Start menu cursor:** the cursor remembers its last position. Press `START` alone and read the ▶ before pressing `A`.

**Ledges:** a long route returns "no path" across ledges. Target a nearer tile past the ledge.

**CUT:**
1. Face the tree.
2. Press `START`, go to POKéMON → PARAS, then `A×4`.
3. Press `B,B`.

**SURF:**
1. Face the water.
2. Press `START`, go to POKéMON → BLASTOISE, then `A,A`.
3. Press `A`.

**Warp ids:** `dest_warp_id` N means warp list entry **N-1**.

**Card Key gates (`G`):** face the gate, press `A`, then `["B","B"]`.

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
| Fire, rock or ground types (Cinnabar Gym, Blaine) | SURF (1) |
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

- Cure paralysis before any boss.
- **If you black out:** note where you woke up, store it, and walk back.

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| Quiz intro | `A×3` per call (stop at the YES/NO box) |
| Item received | `B×6` |
| Trainer speech | `A×6` |
| Foe fainted / EXP text | `A×6` |
| Victory / badge text | `A×10`, then `A×6,B×4` |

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
        if n==(TX,TY) or (g[n[1]][n[0]] in '.~DW' and n not in WP):prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:result='NO PATH from '+str(s)
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append((prev[c][1],c));c=prev[c][0]
    path=path[::-1];ch=path[:8]
    result={'from':s,'chunk':[m for m,_ in ch],'chunk_end':ch[-1][1] if ch else s,'total':len(path),
            'checkpoints':[path[i][1] for i in range(7,len(path),8)]}
```

- The target tile is always accepted, even if it is an `O`, an NPC or a warp.
  - For an item ball, quiz machine or NPC, target the stand tile and then face the object.
- `W` counts as walkable for surfing. On land, check that the path avoids `W`.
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
| Viridian, Cinnabar | Find it with WARP LIST, then store it. |

**Known routes (verified):**
- **Pallet → Cinnabar:**
  1. SURF from Pallet (8,15), facing LEFT.
  2. `DOWN×4` → Route 21.
  3. Stay at x=8 and press `DOWN×10` repeatedly.
- **Cinnabar → Pallet:** the reverse. SURF north along x=8 with `UP×10` repeatedly.
- **Viridian ↔ Pallet:** Viridian (20,35) → Route 1 → Pallet (10,1).
- **Route 2 → Viridian:**
  1. CUT the tree at (12,68) from (13,68).
  2. Walk from (8,71) DOWN → Viridian (18,1).

## Knowledge management

- Memory writes take one turn each. Do them only in calm overworld moments, never mid-battle, mid-dialog or mid-quiz.
- After the Volcano badge, store:
  - the Gym solution (plan step 4),
  - the `mem_0035` update,
  - the Cinnabar Center coordinates.
- After the Earth badge, store how the Viridian Gym was opened and solved.

*This block is updated over time by the evolution loop.*
