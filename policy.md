# Strategic Guidance (v84)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (7):** Boulder, Cascade, Thunder, Rainbow, Soul, Marsh, Volcano.
  - Still missing: **Earth (Viridian Gym)**. You are inside that gym now.
- **Story done:** Rocket Hideout, Pokémon Tower, Snorlax, Silph Co., Mansion, Cinnabar Gym, and the rest. Cinnabar memories are already stored. **Do not write them again.**
- **Position at step 7700:**
  - You are in **ViridianGym at (17,2)**, HP 154/170.
  - Giovanni stands at **(2,1)**.
  - The Blackbelt at **(10,1)** is beaten. He now blocks his tile like a wall.
- **Team:**
  - BLASTOISE, about Lv51. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
  - **SURF has only about 8 PP left.** Save it for Giovanni and use BUBBLEBEAM (3) on gym trainers.
  - Paras knows CUT.
- **Bag:** full or nearly full. Free a slot with BAG ACTIONS before picking up any story item.

---

## THE #1 PROBLEM RIGHT NOW: empty turns from pixel-counting

Steps 7686–7700 were 15 turns with no action. In each one, the agent tried to locate arrow tiles by measuring the screenshot in pixels. That never works.

**Hard rules for the Viridian Gym:**

1. **Never compute tile positions from pixels or screen columns.** Arrow tiles are invisible in the grid. You learn where they are only by **stepping and reading `Coords`**.
2. **Never spend a turn "thinking about the layout."** If you are unsure, do one of these:
   - run PATH CODE with the current `block` list and `n:2`, or
   - press ONE direction (a probe).
3. **If the previous turn had no tool call,** this turn is PATH CODE to (2,2) with the block list below. Use at most 10 words of reasoning and no analysis.
4. **Use short chunks in this gym (`'n':2`).** This way a push is detected right away and you know which tile caused it.

### Arrow-tile probing procedure

1. Press PATH CODE's 2-move chunk.
2. Compare the new `Coords` with `chunk_end`.
   - **They match:** rerun PATH CODE.
   - **They differ and there was no battle:** the first tile of the chunk that you did not end on is an arrow. Add **that tile** to `block` and rerun. Do not reason about where it pushed you; just rerun from the new `Coords`.
3. If PATH CODE returns NO PATH, remove the **most recently added** block tile, or try an alternate target: (2,2), (3,1), (1,1), (2,3), (3,2).
4. After about 6 probes, spend one calm turn storing the confirmed arrow tiles with `process_memory` (id `viridian_gym_arrows`). Do this once, then update it.

### Current suspected arrow tiles (start the block list with these)

Use `block = [[11,2],[12,2],[13,2],[14,2],[15,2],[16,2],[16,10],[16,11],[12,14],[4,13]]`.

These come from the evidence below:

| Chunk from → toward | Where you actually ended | What it suggests |
|---|---|---|
| (11,14) → (4,13) | (13,14) | A push sends you back east around x 4–12 on rows 13–14 |
| (13,14) → (16,9) | (16,12) | (16,10) and (16,11) push you down |
| (18,6) → (17,1) | (11,1) | Row 1 slides you west to the Blackbelt |
| (11,1) → (6,4) | (17,2) | Row 2 pushes you east |

**The likely route to Giovanni:** the west side (x ≤ 9) is probably reached from the **south**, not along rows 1–2, because the Blackbelt blocks (10,1). Prefer targets that approach (2,2) from below.
- If row 1 or row 2 keeps throwing you east, target **(9,5)** or **(5,5)** first, then (2,2).

---

## Immediate plan (one call per turn)

1. **Reach Giovanni.**
   1. Run PATH CODE to (2,2) with `block` above and `'n':2`, then follow the probing procedure.
   2. On arrival, face UP and press `A`.
2. **Gym trainers on the way:**
   - Use `A×6` through their speech.
   - Use BUBBLEBEAM (3) on fighting types to save SURF PP.
3. **Giovanni (ground/rock types expected):**
   - Use SURF (1) with `A×4` every turn.
   - When SURF PP runs out, use BUBBLEBEAM (3), which is also water type.
   - If HP falls below 70, use a potion: `DOWN,A`, the counted DOWNs, then `A×3`.
4. **Badge text:**
   1. Press `A×10`, then `B×8`.
   2. Confirm that the badge count in the state text is 8.
5. **After the 8th badge:**
   1. On calm turns, store one memory about how the gym was solved, including the arrow tiles.
   2. Leave the gym, run WARP LIST, find the Viridian Center, and heal. Store the Center coordinates.
   3. Go west to Route 22, then north to Route 23 and Victory Road. Expect STRENGTH boulders there.
   4. Consider RARE CANDY (BAG ACTIONS) and trainer EXP before the League.

---

## General turn rules

1. **After pressing a chunk, the next call is ALWAYS PATH CODE.** Use at most one sentence.
2. **When a battle or dialog starts, the next call is ALWAYS `press_buttons`.** During any text, `["A","A","B","B","B","B"]` is safe.
3. Your position is the `Coords` in the state text. **Never use screenshot pixels for coordinates.**
4. **Reasoning is at most 2 sentences** in the form `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make **exactly one tool call, never zero.**
5. **Press chunks exactly as returned.**
6. **If the same failure happens 3 times, change something:** the target, the block list, or the approach direction.

## Defaults when unsure

| Situation | Default action |
|---|---|
| Previous turn empty / you are deliberating | PATH CODE to the current target with the block list, `n:2` |
| Just pressed a chunk | PATH CODE |
| Chunk ended off `chunk_end`, no battle | Add the first missed path tile to `block`, then PATH CODE |
| Location just changed | WARP LIST |
| Wild battle | `["A"]` → `["DOWN","RIGHT","A"]` → `["A","A"]` |
| Dialogue / trainer text | `["A","A","A"]` |
| Badge, TM or item text | `["A","A","B","B","B","B"]` |
| "Will you change Pokémon?" or "about to use" | `["B"]` (if it is still showing, `["B","B"]`) |
| Menu you don't need | `["B","B","B"]` |
| NO PATH | Remove the last added block tile or pick an alternate stand tile |

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run** with the 3-call escape.
- **Picking moves:**
  - `A×4` reuses the remembered move.
  - To change moves, press `A`, read the ▶, then in **one** call press UP/DOWN to the move and `A×4`.

**Move choice:**

| Foe | Move |
|---|---|
| Gym trainers (fighting types, Machop/Machoke) | BUBBLEBEAM (3). It worked at steps 7668–7680. |
| Giovanni, rock/ground types | SURF (1), then BUBBLEBEAM (3) when SURF PP hits 0 |
| Water foes | STRENGTH (4) |
| Grass foes | STRENGTH (4), with BITE (2) as the backup |

**Prompts during battle:**
- **After a foe faints:** press `A×6`, then `["B"]` at the switch prompt.
- **Move-learn prompt:** `A×3`, `B`, `A×3`. Never forget SURF, BITE, BUBBLEBEAM or STRENGTH.

**Heal thresholds:**

| Situation | Heal below |
|---|---|
| Wild battle | 40 HP |
| Trainer | 70 HP |
| Gym leader | Start above 125 HP |

**If you black out:** you wake at a Center, probably Viridian's. Store its coordinates and walk back.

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

**Args:** `{'x':X,'y':Y,'block':[[x,y],...],'n':2}`.
- `n` is the chunk length. Use 2 in gyms with hidden tiles and 8 elsewhere.
- Optional `'warps_ok':True` allows stepping onto pads.
- Optional `'sx','sy'` searches from another start tile. This is REACH CHECK.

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

**How to use the result:**
- `chunk_tiles` lists each tile the chunk visits. If you end off `chunk_end`, the first tile in `chunk_tiles` that you never stood on, or the one you were pushed from, is the arrow. Block it.
- The target tile is always accepted. For an NPC, target the stand tile and then face the NPC.
- On land, make sure the path avoids `W`.

**The skill library does not accept changes. Do not add or update skills.**

## Other tools

**WARP LIST (`run_code`):**
```python
d=tools['get_map_data']()
result=[(i+1,w['x'],w['y'],w.get('dest_map')) for i,w in enumerate(d.get('warps',[]))]
```

**BAG ACTIONS:**
1. Press `START` alone, read the ▶, go to ITEM, and press `A`.
2. Press DOWN (slot−1) times, then `A`.
3. **USE:**
   - Press `A`, then `A` on BLASTOISE.
   - Press `A×4` through the text.
   - Close with `B×3`.
4. **TOSS:**
   - Press `DOWN,A`.
   - Raise the quantity to the full stack.
   - Press `A,A`, then `B×3`.
   - **Never toss** HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.

**Pokémon Center:** `UP×4, A×8`, then `A×5, B×5`.

**read_guide:** it is closed until a long stretch without a milestone. Don't rely on it here.

## Verified lessons

- **Viridian Gym:** arrow/spinner tiles are invisible in the grid and push you several tiles. Only `Coords` differences reveal them. Pixel analysis wasted 15 turns.
- **Beaten trainers** block their tile.
- **Wild escape:** `["A"]` → `["DOWN","RIGHT","A"]` → `["A","A"]`.
- **SURF out of battle:**
  1. Face the water and press `START`.
  2. Select POKéMON.
  3. Press `A,A` on BLASTOISE.
  4. Press `A`.
- **CUT:** face the tree, press `START`, go to POKéMON → PARAS, press `A×4`, then `B,B`.
- **Start menu cursor:** it remembers its last position. Read the ▶ before pressing `A`.
- **Ledges:** a long route returns NO PATH across ledges. Target nearer tiles.

**Known routes (verified):**
- **Viridian ↔ Pallet:** Viridian (20,35) → Route 1 → Pallet (10,1).
- **Cinnabar → Pallet:** Route 21 along x=11 with `UP×10`.

## Knowledge management

- Memory writes take one turn each. Do them only in calm overworld moments.
- **To store next, one each:**
  - `viridian_gym_arrows` (the confirmed arrow tiles and their push direction),
  - how Giovanni was reached,
  - the Earth badge result,
  - the Viridian Center coordinates.

*This block is updated over time by the evolution loop.*
