# Strategic Guidance (v80)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (6):** Boulder, Cascade, Thunder, Rainbow, Soul, Marsh.
  - Still missing: **Volcano (Cinnabar)** and **Earth (Viridian)**.
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone.
  - SURF, STRENGTH, CARD KEY.
  - Silph Co. (MASTER BALL), Saffron Gym.
  - Surfed Route 21 to Cinnabar.
  - **Mansion Gym key taken at step 7175.** It is stored as memory `mem_0035`.
    - The ball vanished from the map, which means it was picked up. Do not re-doubt this.
    - The real test is the Cinnabar Gym door.
- **Escaped B1F (step 7291).** You went through the B1F gate (26,17) and took the stairs to **1F, arriving at (21,24)**.
  - The 1F stairs warp tile is (21,23). Keep it in `block` while pathing on 1F.
- **Now (step 7300):**
  - You are on **1F at (21,18)**, with HP 161.
  - You were blocked going UP into the 1F gate **(20,17)–(21,17)**. It is **closed**.
  - Your goal is a 1F exit door that leads to CINNABAR_ISLAND.
- **Team:**
  - BLASTOISE, about Lv50. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4). Keep these moves.
  - Paras knows CUT.
- **Key items:** CARD KEY, S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, HELIX FOSSIL, TOWN MAP, MASTER BALL, the Mansion key, and TMs.
- **Bag:** it was full at step 7091. Before picking up any future story item, free a slot with BAG ACTIONS.

---

## KEY MANSION LESSON (verified steps 7253–7299)

**All Mansion switches flip ONE shared on/off state that controls the gates on EVERY floor.**

- There are two gate sets. When one set is open, the other is closed.
- After pressing (20,3), the B1F gate (26,17) **opened**, and the 1F gate (20,17) became **closed**.
- So any switch on any floor flips the whole Mansion. To open a closed gate, press **any reachable switch once**, on whichever floor you can reach.
- **Do not count presses per switch.** Count the total toggles, and test by walking into the gate.
- **The DOWN step after a switch is useless at B1F (20,4).** (20,5) is a wall. After the "Who wouldn't?" text, press `["A"]` only, then run PATH CODE.

---

## Immediate plan (one call per turn)

1. **REACH CHECK each 1F exit first.**
   - Run WARP LIST on 1F and note every warp with `dest_map` CINNABAR_ISLAND. Expect warps at about (4,27), (5,27), (26,27) and (27,27).
   - For each one, run PATH CODE with `args={'x':X,'y':Y,'warps_ok':True,'block':[[21,23],[20,17],[21,17]]}`.
   - **If any exit gives a path,** press `chunk`s to it, then go to step 3.
   - **If the 1F switch (2,5) has a path to (2,6),** go there, press it (switch steps below), then rerun PATH CODE to the exits without blocking (20,17) or (21,17).
2. **If nothing is reachable,** go back down to B1F and flip the state there.
   1. Run PATH CODE to (21,23) with `warps_ok:True`. You arrive on B1F at about (23,22).
   2. Run PATH CODE to (18,26) with `block:[[19,25]]`.
   3. Face UP and press switch (18,25): `["UP","A","A"]`, then `["A","A"]`, then `["A"]`.
   4. Run PATH CODE to the stairs (23,22) with `warps_ok:True`.
   5. Back on 1F, run PATH CODE to an exit. The (20,17) gate should now be open.
   - **Fallback:** run BAG LIST. If it shows an **ESCAPE ROPE**, use it. It ignores all gates.
3. **In Cinnabar:**
   - Run WARP LIST, then find and store the Pokémon Center. Heal there.
   - Then enter the Gym.
     - If the door is still locked, the key was not taken. Go back to B1F (5,13) and check.
4. **On the first calm turn in Cinnabar,** update `mem_0035` with this line:
   "Mansion switches flip ONE global state affecting all floors: B1F gate (26,17) open ⇔ 1F gate (20,17) closed. Press any reachable switch to flip. Key taken step 7175."
5. **Cinnabar Gym:**
   - Use SURF (1) on everything.
   - Answer quiz machines by reading the screen. A wrong answer only means a trainer fight.
   - Start the leader fight above 125 HP.
   - Badge text: `A×10`, then `A×6,B×4`.
6. **Earth badge:**
   - Surf north via Route 21 to Pallet, then take Route 1 north to Viridian.
   - Test the Viridian Gym door.
   - On the first calm turn after the badge, store a memory entry.

---

## Empty-turn rule (still the #1 risk)

**What went wrong (steps 7251–7300):** 3 of 50 turns were empty, down from 9. This is better, but steps 7252, 7266 and 7268 still produced no call.
- At step 7266 the agent wrote a paragraph doubting whether a switch press "registered". The answer was simply to walk to the switch and press it.

**Hard rules:**
1. **After pressing a chunk, the next call is ALWAYS PATH CODE.** Use at most one sentence.
2. **When a battle or dialog starts, the next call is ALWAYS `press_buttons`.**
   - "appeared" → `["A"]`.
   - Any other text → `["A","A","A"]`.
3. **Map questions are answered by code, never by reading rows.**
   - "Is A connected to B?" → REACH CHECK.
   - "What's left of my path?" → rerun PATH CODE.
4. **Trust PATH CODE and the state text.** Don't recall the original game's layout or rules.
5. **Reasoning is at most 2 sentences with at most 2 coordinate pairs.** Don't speculate about whether past presses "registered". Test by walking.
6. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make the call. **Exactly one tool call, never zero.**
7. **If the previous step was empty, this turn is one call from the defaults table, with at most 10 words of reasoning.**
8. **Don't compose movement sequences yourself.** Only press `chunk`s from PATH CODE.
   - The exception is the 1–3 button switch and facing moves listed in this prompt.
9. **Screen-to-world conversion:** a sprite at screen tile (c,r) is at world **(px+c-4, py+r-4)**.
10. **Gates are invisible to code.** The only test is walking into one.

## Defaults when unsure

| Situation | Default action |
|---|---|
| Just pressed a chunk (any result) | PATH CODE |
| Wild battle, "appeared" text | `["A"]` |
| Wild battle menu, cursor on FIGHT | `["DOWN","RIGHT","A"]` |
| "Got away safely" | `["A","A"]`, then PATH CODE next turn |
| Dialogue, **not** in front of a switch | `["A","A","A"]` |
| Switch dialog ("A secret switch!" / "Press it?") | `["A","A"]`, then `["A"]` |
| "No more room for items" | `["B","B"]`, then free a slot (BAG ACTIONS) |
| Repeat or locked text | `["B","B"]` |
| Trainer or battle text | `["A","A","A"]` |
| "Will you change Pokémon?" or "about to use" | `["B"]` |
| Menu or bag you don't need | `["B","B","B"]` |
| Overworld, target known | PATH CODE |
| Overworld, target unknown | WARP LIST |
| Map shows walkable but you are blocked | Add the tile and its gate partner to `block`, then rerun PATH CODE |
| PATH CODE returns NO PATH in the Mansion | Press any reachable switch (on any floor), then retry |
| `nav_to` in the Mansion | Don't. It gives `'grid'` errors there. |
| At a map edge and the map didn't change | Shift one tile sideways, then press the edge direction ×2 |

---

## Verified lessons

**Item pickup:**
- After pressing A while facing a ball:
  - The ball vanishes from the map/objects → it was picked up.
  - The ball stays and you see "No more room for items" → the bag is full.
- The bag is shared by all items, key items included. Free a slot before story items.

**Wild battle escape (verified many times):**
- Use 3 calls:
  1. `["A"]`
  2. `["DOWN","RIGHT","A"]`
  3. `["A","A"]`
- Then rerun PATH CODE.
- Battles often interrupt chunks in the Mansion. This is normal.

**Pokémon Mansion (verified):**
- **Switches:**
  - Stand **below** the statue, face UP, and press A. Then answer YES.
  - Every switch flips the same global gate state on all floors (see the key lesson above).
- **Gates:** the grid shows them as `.`. Gates are 2 tiles wide, so block both tiles.
- **1F:**
  - Gates at (14,3), (16,7), (24,13), (20,17).
  - The switch is at (2,5), pressed from (2,6).
  - Stairs (5,10) → 2F.
  - Stairs (21,23) → B1F (23,22). Coming up from B1F, you arrive at about (21,24).
- **2F:** (7,10) → 3F, arriving at (7,11).
- **3F:**
  - Switch at (10,5), pressed from (10,6).
  - Hole: DOWN from (16,12) drops you to 1F (16,14).
- **B1F:**
  - Switches:
    - (18,25), pressed from (18,26).
    - (20,3), pressed from (20,4). (20,5) below it is a wall.
  - Gate at (26,17)–(27,17).
  - A ball at (19,25) blocks that tile.
  - The key was at (5,13) and has been taken.

**Start menu cursor:** the cursor remembers its last position. Press `START` alone and read the ▶ before pressing `A`.

**Ledges:** a long route returns "no path" across ledges. Target a nearer tile past the ledge.

**CUT:**
1. Face the tree.
2. Press `START`, then go to POKéMON → PARAS, then `A×4`.
3. Press `B,B`.

**SURF:**
1. Face the water.
2. Press `START`, then go to POKéMON → BLASTOISE, then `A,A`.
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
4. **To USE an ESCAPE ROPE:** press `A`. It warps you to the last Pokémon Center you used.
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

- **Wild battles: run** with the 3-call sequence above.

**Trainer move choice:**

| Foe | Move |
|---|---|
| Fire, rock or ground types (Cinnabar Gym, Mansion) | SURF (1) |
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
- When using `warps_ok:True`, add any warp you must *not* step on (for example the 1F stairs (21,23)) to `block`.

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

- The target tile is always accepted, even if it is an `O` or a warp. When an item ball is the target, stop at the neighbouring tile instead (target the tile next to it) and face the ball.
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

- Memory writes take one turn each. Do them only in calm overworld moments.
- **On the first calm turn in Cinnabar,** update `mem_0035` with the global-switch line from plan step 4.
- After the Cinnabar Gym, store:
  - the Center location,
  - how the Gym was solved,
  - the badge count.

*This block is updated over time by the evolution loop.*
