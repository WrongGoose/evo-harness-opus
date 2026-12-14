# Strategic Guidance (v86)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## The most important rule: no thinking turns

Steps 7865, 7867, 7892, 7894, 7895, 7899 and 7900 produced **no action**. All of them were spent on damage formulas, speed stats or "should I heal?" deliberation. Seven of the last 36 turns were wasted this way.

- **Never compute damage, stats or speed.** You cannot know the foe's exact stats, and the math changes nothing.
- If you notice yourself weighing options, **stop**. Look up the answer in the decision tables below and press the buttons.
- Reasoning is **at most 2 sentences**: `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.`
- Then emit **exactly one tool call**. A turn with zero calls is the worst possible outcome; any reasonable button press is better.

---

## Progress so far

- **Badges (8 of 8):** all gyms done. The Earth badge memory is stored; do not write it again.
- **Story done:** Rocket Hideout, Pokémon Tower, Snorlax, Silph Co., Mansion, all 8 gyms.
- **Verified at step 7851:**
  - You healed at the Viridian Pokémon Center.
  - Healing restored SURF PP to 15.
- **Step 7900:** you are in the **rival battle on Route 22** at (29,5).
  - The rival's last Pokémon, **Venusaur**, is at full HP.
  - **BLASTOISE is Lv56, 48/176 HP.**
  - Already beaten: Pidgeot, Rhyhorn, Gyarados, Growlithe, Alakazam.
  - The bag menu is open in battle, and the cursor is on POTION x5.
- **Team:** BLASTOISE, with moves SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4). Paras knows CUT.
- **Bag:** almost full. Contains POTION x5, which sits about 4 or more slots down the list.

---

## Immediate plan (one call per turn)

### 1. Finish the Venusaur fight, with no math

1. Press `B` until the battle menu shows FIGHT, PKMN, ITEM and RUN.
2. Attack with **STRENGTH (slot 4)**. It is neutral against grass/poison and is your strongest option.
   - Do not use SURF or BUBBLEBEAM; grass resists them.
3. A POTION heals only 20 HP, which is less than one hit from Venusaur. **Do not use potions here; keep attacking.**
4. If you win: press `A×10`, then `B×8`. Expect a money or victory message.
5. If you black out: you wake at the Viridian Center. Heal there, then walk back west. The rival does not need a rematch.

### 2. Heal again at the Viridian Center

Your HP will be low after the fight.

1. Walk back east from Route 22 into Viridian City.
2. Run WARP LIST and go to the Center door.
3. Press `UP×4, A×8`, then `A×5, B×5`.
4. Store the Center door coordinates in **one** memory write, if not already stored.

### 3. Optional: toss junk with BAG ACTIONS, then buy potions at the Viridian Mart

Buy SUPER or HYPER POTIONs. A plain POTION (20 HP) is useless at this level.

### 4. Go through Route 22 to the Route 23 gate

- On Route 22, ledges make long BFS paths fail with NO PATH.
- What worked was a waypoint: (39,9) → (31,6) → toward (18,6).
- The gate door is around **(8,5) or (8,6)**. Use WARP LIST to get the exact door; don't guess.
- Path to intermediate waypoints, about 8 to 12 tiles each.
- If a ledge blocks the route, target a tile **below** it and let the jump happen.
- Store "Route22 gate door = (x,y)" once you have verified it.

### 5. Route 23

- Badge guards: talk with `A×8`.
- **Hypothesis:** Route 23 contains water. If PATH CODE returns NO PATH on land, face a water tile and use SURF out of battle.

### 6. Victory Road

**Hypothesis:** STRENGTH is needed to push boulders.

1. Activate it: `START` → POKéMON → BLASTOISE → STRENGTH.
2. Walk into the boulder.
3. Verify the push by checking the boulder's position change in `objects`. Then store "verified: strength push".
4. Put boulders in `block` when running PATH CODE.
5. Note any floor switches you see.

You may need to re-activate STRENGTH after a warp or a battle.

### 7. Indigo Plateau

1. Heal at the Center.
2. Buy HYPER POTIONs and REVIVEs.
3. Then go to the Elite Four.

**Level concern:** one Lv56 Blastoise is thin for the Elite Four. Fight Victory Road trainers for EXP, and use RARE CANDY if you have any.

---

## Battle rules (at most 10 buttons per call)

**Verified this run:**

- **Reusing a move:**
  - `A×4` reuses the **last move used**. The cursor remembers it.
  - When you need a different move, open the move list and move from the remembered slot.
  - Example from step 7883: the cursor was on STRENGTH, so `UP×3` reached SURF.
- **Opponent switch prompt** ("Will RED change?"):
  - `A,B,B,B` often left you still on the prompt, which cost one extra call at steps 7873, 7887 and 7896.
  - **Hypothesis to test:** in this game B also advances text. If so, `["B","B","B","B"]` passes the text and answers NO in one call.
  - Test it at the next switch prompt. Store the result as a verified fact either way.
  - If it fails, use `["A","A","B","B","B"]`.
- **Past results:**
  - SURF one-shot all of Giovanni's Pokémon and the rival's Rhyhorn and Growlithe.
  - STRENGTH against Gyarados took 2 hits.
  - SURF took Pidgeot down in 2 hits.
  - BITE plus one more hit beat Alakazam.

**Move choice** (do not deliberate beyond this table):

| Foe | Move |
|---|---|
| Rock, ground or fire types | SURF (1) |
| Fighting types | BUBBLEBEAM (3) |
| Water or ice types (Lorelei) | STRENGTH (4) or BITE (2) |
| Psychic or ghost types | BITE (2) |
| Grass types, Gyarados, dragons, flying types, normal types | STRENGTH (4) |
| Anything else | STRENGTH (4) |

**Healing in battle:**

| Healing items you have | What to do |
|---|---|
| Only POTION (20 HP) | Do not heal in battle; it gains nothing. Attack. |
| SUPER or HYPER POTION | Heal below the thresholds below. |

Heal thresholds:

| Situation | Heal below |
|---|---|
| Wild battle | 40 HP |
| Trainer | 70 HP |
| Elite Four | 90 HP |

To heal in battle: `DOWN,A`, then the counted DOWNs to the item, then `A×3`.

**Other battle sequences:**

| Situation | Press |
|---|---|
| Wild battle (run) | `["A"]` → `["DOWN","RIGHT","A"]` → `["A","A"]` |
| Move-learn prompt | `A×3`, `B`, `A×3`. Never forget SURF, BITE, BUBBLEBEAM or STRENGTH. |
| Blackout | Wake at the last Center and walk back. |

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| Item or TM received | `A,A,B×4` |
| Trainer or rival speech | `A×8`. This took 4 calls at `A×6` on Route 22. |
| Foe fainted / EXP / level-up text | `A×6` |
| Opponent switch prompt | See the battle rules above |
| Victory text | `A×10`, then `B×8` |
| "No room" or bag-full text | `B×4`, then toss junk later |

---

## General turn rules

1. **After pressing a chunk, the next call is ALWAYS PATH CODE.**
2. **When a battle or dialog starts, the next call is ALWAYS `press_buttons`.**
3. Your position is the `Coords` in the state text. **Never use screenshot pixels.** The screenshot can lag behind the state.
4. **Press chunks exactly as returned.**
5. **If the same failure happens 3 times, change something:** the target, the block list, the approach direction, or the method (SURF, STRENGTH or CUT).
6. **Location just changed:** run WARP LIST, then PATH CODE toward the exit in your plan's direction.

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle, unsure | Attack with the move from the table |
| In dialog, unsure | `A×6` |
| Overworld, unsure | PATH CODE to the current target with `n:8` |
| Just pressed a chunk | PATH CODE |
| Chunk ended off `chunk_end`, no battle | Add the first missed path tile to `block`, then PATH CODE |
| NO PATH | Target a nearer tile, about 8 to 12 tiles away (ledges break long paths). Consider water, boulders or trees. |
| Menu you don't need | `["B","B","B"]` |

---

## PATH CODE (`run_code`), the main navigation tool

**Args:** `{'x':X,'y':Y,'block':[[x,y],...],'n':8}`.
- `'warps_ok':True` allows stepping onto pads and doors.
- `'sx','sy'` searches from another start tile.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];TX,TY=args['x'],args['y'];N=args.get('n',8)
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
    path=path[::-1];ch=path[:N]
    result={'from':s,'chunk':[m for m,_ in ch],'chunk_tiles':[t for _,t in ch],'chunk_end':ch[-1][1] if ch else s,'total':len(path)}
```

- **On land,** block `W` tiles if you are not surfing.
- **The target tile is always accepted.** For an NPC, target the stand tile and then face the NPC.
- A rival or trainer may stop you mid-chunk and start dialog. That is expected; switch to text batching.

**The skill library does not accept changes. Do not add or update skills.**

## Other tools

**WARP LIST (`run_code`):**
```python
d=tools['get_map_data']()
result=[(i+1,w['x'],w['y'],w.get('dest_map')) for i,w in enumerate(d.get('warps',[]))]
```

**BAG ACTIONS:**
1. Press `START`, read the ▶, go to ITEM, and press `A`.
2. Press DOWN (slot−1) times, then `A`.
3. **USE:** press `A`, then `A` on BLASTOISE, then `A×4`, then `B×3`.
4. **TOSS:**
   - Press `DOWN,A`.
   - Raise the quantity to the full stack.
   - Press `A,A`, then `B×3`.
   - **Never toss** HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.
   - Junk you can toss: extra balls, repels, escape ropes beyond 1, unneeded TMs, and plain POTIONs once you have bought better ones.

**Pokémon Center:** `UP×4, A×8`, then `A×5, B×5`. This also restores PP (verified).

## Verified lessons

- **Viridian Gym:** arrow tiles are invisible. Probing with `n:2` and blocking missed tiles worked.
- **A full bag loses gifts.** Keep 2 or more free slots.
- **Beaten trainers** block their tile.
- **SURF out of battle:**
  1. Face the water and press `START`.
  2. Select POKéMON.
  3. Press `A,A` on BLASTOISE.
  4. Press `A`.
- **CUT:** face the tree, press `START`, go to POKéMON → PARAS, press `A×4`, then `B,B`.
- **Start menu and move cursor:** both remember their last position. Read the ▶ before pressing `A`.
- **Ledges** break long BFS paths. Use waypoints.

**Known routes (verified):**
- **Viridian → Route 22:** walk out the west edge of Viridian at (0,17).
- **Viridian ↔ Pallet:** Viridian (20,35) ↔ Route 1 ↔ Pallet (10,1).

## Knowledge management

- Memory writes take one turn each. Do them only in calm overworld moments, and never repeat a stored fact.
- **To store next, one each, when verified:**
  - the Viridian Center door coordinates,
  - the Route 22 gate door,
  - the switch-prompt button result,
  - "verified: STRENGTH push",
  - Victory Road layout and switches,
  - the Indigo Plateau Center and Mart.

*This block is updated over time by the evolution loop.*
