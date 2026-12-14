# Strategic Guidance (v87)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## The most important rule: every turn ends in one tool call

These steps produced **no action**:

- 7959, 7970, 7992, 7997, 7999 and 8000.
- 7998 is also on this list. It spent the whole turn wondering whether the rival battle is required, then emitted nothing useful.

That makes 7 of the last 50 turns wasted.

- **Never compute damage, stats or speed.** Never debate a question that the plan below already answers.
- Reasoning is **at most 2 sentences**: `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.`
- Then emit **exactly one tool call**. If you are unsure, use the "Defaults when unsure" table. Any reasonable press beats an empty turn.
- **Right after a blackout or a location change**, the next call is always **WARP LIST**. Do not reflect first.

---

## Progress so far

- **Badges (8 of 8):** all gyms done. All story events through the Mansion are done.
- **Lost to the rival on Route 22 twice.** Both times you lost to his **last Pokémon, Venusaur**.
  - The last loss was at step 7996.
  - Blastoise reached Venusaur with only 48 HP, did one STRENGTH hit (156 → 102), then fainted.
- **Step 7998:** blacked out and woke at **Viridian City (23,26)**, just outside the Center. Fully healed.
- **Team:**
  - BLASTOISE **Lv57**, 180 max HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
  - Weedle Lv3 and Paras Lv9, which knows CUT. Both are useless in battle.
- **Money:** $18,944. The bag is almost full and its healing items are only POTION x5.

### Verified facts from this fight

- **The rival battle is mandatory.**
  - Walking west on Route 22 at about (29,5) re-triggers it after every loss.
  - It blocks the way to the gate. Do not try to bypass it.
- **The rival's order:** Pidgeot, Rhyhorn, Gyarados, Growlithe, Alakazam, Venusaur.
- **Where the HP goes:**
  - Gyarados takes about 57 HP.
  - Alakazam takes about 62 HP.
  - Venusaur hits for about 37 per turn and needs **3 STRENGTH hits**.
  - So Blastoise needs **about 120 or more HP when Venusaur comes out**.
- **The rival keeps your EXP when you lose.** Blastoise went from Lv56 to 57.
- **The switch prompt:** pressing `B×4` does **NOT** answer it. What works is `A` (1 or 2 times) until the YES/NO box appears, then `DOWN,A`.

---

## Immediate plan: get real healing items, then beat the rival

You cannot win with plain POTIONs. They heal 20 HP, which is less than Venusaur's 37-HP hit.

### Step 1: Check the bag (one call)

Read the item list in the state text. Look for any of these:

- SUPER POTION, HYPER POTION, FULL RESTORE or MAX POTION
- REVIVE
- ELIXIR
- X ATTACK or X DEFEND
- RARE CANDY

If you have RARE CANDY, use all of it on BLASTOISE with BAG ACTIONS → USE.

### Step 2: Check the Viridian Mart (hypothesis)

The Viridian Mart might sell only basic items. To test it:

1. Run WARP LIST, then PATH CODE to the Mart door.
2. Talk to the clerk at the counter with `A`, choose BUY, and read the stock.
3. Store the result with one memory write: "Viridian Mart stock = ...".

If it sells SUPER or HYPER POTIONs, buy about 8 and go to Step 4.

### Step 3: If Viridian has no good potions, go to the Cinnabar Mart

The Cinnabar Mart is expected to sell HYPER POTION and REVIVE. You have been to Cinnabar before (the Mansion).

1. Walk Viridian (20,35) south through Route 1 to Pallet Town. This route is verified.
2. Go to Pallet's south shore, face the water, and SURF out of battle.
3. Surf south along Route 21 to Cinnabar Island.
4. Fight Route 21 trainers you meet. They are free EXP.
5. On Cinnabar:
   - Buy about **8 HYPER POTIONs**, plus **2 REVIVEs** if you can afford them.
   - Heal at the Cinnabar Center.
   - Store the Mart and Center door coordinates, one write.
6. Toss junk first if the bag is full. Use BAG ACTIONS; plain POTIONs and extra balls are tossable.

**Fallback if Cinnabar can't be reached:** grind Blastoise on the Route 21 water by surfing around. Then re-fight the rival. Every attempt also gives EXP.

### Step 4: Heal at Viridian, then fight the rival

1. Heal at the Viridian Center so a loss respawns you nearby: `UP×4, A×8`, then `A×5, B×5`.
2. Walk west out of Viridian at (0,17) and head toward (29,5) on Route 22.
3. **In-battle healing rule for this fight:** use a HYPER POTION **when Blastoise has under 120 HP before or while facing Venusaur**, or under 70 HP against anything else.
4. Moves to use:

| Foe | Move |
|---|---|
| Pidgeot | SURF |
| Rhyhorn | SURF |
| Gyarados | STRENGTH |
| Growlithe | SURF |
| Alakazam | BITE |
| Venusaur | STRENGTH |

5. When you win, press `A×10`, then `B×8`.

### Step 5: Route 22 to the Route 23 gate

- Use waypoints: (31,6) → toward (18,6).
- The gate door is around (8,5) or (8,6). Use WARP LIST to get the exact door; don't guess.
- If a ledge blocks the route, target a tile below it and let the jump happen.
- Store "Route22 gate door = (x,y)" once it is verified.

### Step 6: Route 23

- Badge guards: talk with `A×8`.
- If PATH CODE returns NO PATH on land, try SURF out of battle.

### Step 7: Victory Road (hypothesis: STRENGTH pushes boulders)

1. Activate STRENGTH: `START` → POKéMON → BLASTOISE → STRENGTH.
2. Walk into the boulder.
3. Confirm the boulder moved by checking `objects`, then store "verified: strength push".
4. Put boulders in `block` when running PATH CODE.

You may need to re-activate STRENGTH after a warp or a battle. Fight the trainers here for EXP.

### Step 8: Indigo Plateau

Heal at the Center, buy HYPER POTIONs and REVIVEs, then take on the Elite Four.

---

## Battle rules (at most 10 buttons per call)

### Verified

- **Reusing a move:** `A×4`, or `A×5` through leftover text, reuses the **last move used**.
  - The move cursor remembers the last slot.
  - Move UP or DOWN from that slot to reach a different move.
- **Opponent switch prompt** ("Will RED change POKéMON?"):
  1. Press `A` until the YES/NO box appears. This takes 1 or 2 presses; check the screen.
  2. Then press `DOWN,A` to answer NO.
  - `B` does **not** answer the prompt.
- **Optional one-time test (hypothesis):** setting START → OPTION → Battle Style = **SET** may remove the switch prompt entirely.
  - This would save about 2 calls per rival Pokémon.
  - Try it once in calm overworld time, and store the result.

### Move choice (do not deliberate beyond this table)

| Foe | Move |
|---|---|
| Rock, ground or fire types | SURF (1) |
| Fighting types | BUBBLEBEAM (3) |
| Water or ice types | STRENGTH (4) or BITE (2) |
| Psychic or ghost types | BITE (2) |
| Grass types, Gyarados, dragons, flying types, normal types | STRENGTH (4) |
| Anything else | STRENGTH (4) |

### Healing in battle

| Healing items you have | Rule |
|---|---|
| Only POTION | Never heal in battle. Attack. |
| HYPER or SUPER POTION | Heal below 40 HP in a wild battle. |
| HYPER or SUPER POTION | Heal below 70 HP against a trainer. |
| HYPER or SUPER POTION | Heal below 120 HP against the rival's Venusaur. |
| HYPER or SUPER POTION | Heal below 90 HP against the Elite Four. |

To heal in battle: `DOWN,A` (ITEM), then count DOWNs to the item, then `A×3`.

### Other battle sequences

| Situation | Press |
|---|---|
| Wild battle (run) | `["A"]` → `["DOWN","RIGHT","A"]` → `["A","A"]` |
| Move-learn prompt | `A×3`, `B`, `A×3`. Never forget SURF, BITE, BUBBLEBEAM or STRENGTH. |
| Blastoise faints and only Weedle or Paras are left | Send one out and press `A×6` repeatedly until the blackout. Then WARP LIST. |

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| Item or TM received | `A,A,B×4` |
| Trainer or rival speech | `A×8` |
| Foe fainted / EXP / level-up text | `A×6` |
| Victory text | `A×10`, then `B×8` |
| "No room" or bag-full text | `B×4`, then toss junk later |

---

## General turn rules

1. **After pressing a chunk, the next call is ALWAYS PATH CODE.**
2. **When a battle or dialog starts, the next call is ALWAYS `press_buttons`.**
3. Your position is the `Coords` in the state text. Never use screenshot pixels.
4. Press chunks exactly as returned.
5. **If the same failure happens 3 times, change something:** the target, the block list, the approach direction, the method, or the plan.
   - Losing to Venusaur twice with the same setup is this case. That is why you need better items before fighting again.
6. **Location just changed, or you blacked out:** run WARP LIST, then PATH CODE.

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle | Attack with the move from the table |
| In dialog | `A×6` |
| Overworld | PATH CODE to the current target with `n:8` |
| Just woke up or warped | WARP LIST |
| Just pressed a chunk | PATH CODE |
| Chunk ended off `chunk_end`, no battle | Add the first missed path tile to `block`, then PATH CODE |
| NO PATH | Target a nearer tile, about 8 to 12 tiles away. Consider water, boulders or trees. |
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
- **When surfing,** `W` tiles are fine.
- **The target tile is always accepted.** For an NPC or a counter clerk, target the stand tile and then face them.
- A trainer may stop you mid-chunk and start dialog. That is expected; switch to text batching.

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

**Mart:** face the clerk across the counter and press `A`, then BUY. Pick the item, set the quantity with UP/DOWN, press `A`, then confirm YES.

**Pokémon Center:** `UP×4, A×8`, then `A×5, B×5`. This also restores PP (verified). Blackout sends you to the **last Center used**.

## Verified lessons

- **SURF out of battle:**
  1. Face the water and press `START`.
  2. Select POKéMON.
  3. Press `A,A` on BLASTOISE.
  4. Press `A`.
- **CUT:** face the tree, press `START`, go to POKéMON → PARAS, press `A×4`, then `B,B`.
- **Start menu and move cursor** remember their last position. Read the ▶ before pressing `A`.
- **Ledges** break long BFS paths. Use waypoints.
- **A full bag loses gifts.** Keep 2 or more free slots.
- **Beaten trainers** block their tile.
- **Known routes:**
  - Viridian → Route 22: walk out the west edge of Viridian at (0,17).
  - Viridian ↔ Pallet: Viridian (20,35) ↔ Route 1 ↔ Pallet (10,1).

## Knowledge management

Memory writes take one turn each. Do them only in calm overworld moments, and never repeat a stored fact.

Store these next, one each:

- "verified: rival on Route 22 must be beaten; re-triggers after loss; Venusaur needs ~120 HP Blastoise"
- "verified: switch prompt = A until YES/NO, then DOWN,A; B does not work"
- Viridian Mart stock
- The Cinnabar Mart and Center doors
- The Route 22 gate door
- "verified: STRENGTH push"

*This block is updated over time by the evolution loop.*
