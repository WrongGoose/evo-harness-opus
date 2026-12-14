# Strategic Guidance (v88)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## The most important rule: every turn ends in one tool call

**Steps 8061, 8068, 8072, 8079 and 8093 produced no action.** That is 5 of the last 50 turns wasted.

- **8068:** spent the turn debating whether to buy REVIVEs, then emitted nothing.
- **8072 and 8079:** spent the turn re-reading the map instead of pressing.

How to avoid this:

- **Never debate optional purchases, damage, stats or speed.** The plan below already answers those questions.
- Write reasoning in this form, **2 sentences at most**: `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.`
- Then emit **exactly one tool call**. If you are unsure, use the "Defaults when unsure" table. Any reasonable press is better than an empty turn.
- **If you already know the next presses** (for example, the remaining moves of a path), press them now. Do not re-plan.

---

## Progress so far

- **Badges:** 8 of 8. Every story event through the Mansion is done.
- **Rival on Route 22:** you lost twice, both times to his last Pokémon, Venusaur. Blastoise arrived at Venusaur with too little HP and had only POTIONs.
- **Steps 8051–8067:** bought **10 HYPER POTIONs** at the Cinnabar Mart. Money is now **$5,144**.
- **Step 8100:** surfing north on **Route 21 at (7,2)**, just south of Pallet Town, with full HP. The next presses (`UP×3`) should put you in Pallet.
- **Last Center used is Viridian.** A blackout respawns you at Viridian (23,26).
- **Team:**
  - BLASTOISE Lv57, 180 max HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
  - Weedle Lv3 and Paras Lv9. Paras knows CUT. Both are useless in battle.
- **Bag:** full (every slot used). Do not try to buy any new item type without first selling or tossing something.

### Verified facts

- **The rival battle is mandatory.**
  - Walking west on Route 22 at about (29,5) re-triggers it after every loss.
  - Do not try to bypass it.
- **Rival's order:** Pidgeot, Rhyhorn, Gyarados, Growlithe, Alakazam, Venusaur.
- **Damage taken from the rival:**
  - Gyarados takes about 57 HP from Blastoise.
  - Alakazam takes about 62 HP.
  - Venusaur hits for about 37 per turn and needs **3 STRENGTH hits**.
  - So Blastoise needs **about 120 HP or more** when Venusaur comes out.
- **You keep EXP from a rival loss.**
- **Switch prompt** ("Will RED change POKéMON?"): press `A` once or twice until the YES/NO box appears, then `DOWN,A`. `B` does not answer it.
- **Cinnabar Mart:**
  - The BUY list starts with ULTRA BALL. HYPER POTION is the **3rd row** at $1500. Press `DOWN,DOWN,A` to select it.
  - Quantity: UP adds 1. In SELL, pressing DOWN at x01 jumps to the full stack.
  - "Bag full" means the item was NOT bought. To fix it, use SELL (`DOWN,A` from the Mart menu), sell a junk stack, then use BUY again.
- **SURF out of battle:** face the water, press `START`, put the cursor on POKéMON (row 2, so press `DOWN` if the cursor is on POKéDEX), then press `A`, `A`, `A`.

---

## Immediate plan: return to Viridian and beat the rival

### Step 1: Pallet Town, then Viridian

1. Press `UP` until the location changes to Pallet Town. Then run **WARP LIST**.
2. When you reach shore, keep walking. Surfing ends automatically on land.
3. Run PATH CODE to Pallet **(10,1)**, north edge. Walk north through Route 1 to Viridian (20,35).
   - Ledges on Route 1 face south. Use waypoints and do not path through `↓` tiles going north.
4. Run from wild battles.

### Step 2: One prep call (calm overworld)

Do **one** memory write:

> "Cinnabar Mart: HYPER POTION row3 $1500; bag-full blocks buy, SELL junk first; bought 10."

### Step 3: Learn the HYPER POTION slot

1. Press `START` and open ITEM.
2. Note which **slot number** HYPER POTION is in (count from the top).
3. Press `B×3`.
4. Use that count of DOWNs when healing in battle.

### Step 4: Heal and go fight

1. **Heal at the Viridian Center:** `UP×4, A×8`, then `A×5, B×5`. Do this only if HP is below 180.
2. Walk out the west edge of Viridian at (0,17), then go toward (29,5) on Route 22.

### Step 5: Fight the rival

**Healing rule:** use a HYPER POTION when:
- Blastoise is **under 120 HP and Venusaur is out or next**, or
- Blastoise is **under 70 HP** against any other Pokémon.

**To heal in battle:** press `DOWN,A` (ITEM), then DOWN (slot − 1) times, then `A`, `A` (on Blastoise), `A×3`.

**Moves:**

| Foe | Move |
|---|---|
| Pidgeot | SURF |
| Rhyhorn | SURF |
| Gyarados | STRENGTH |
| Growlithe | SURF |
| Alakazam | BITE |
| Venusaur | STRENGTH |

**On a win:** press `A×10`, then `B×8`.

**On a loss:** you wake at Viridian. Run WARP LIST, then heal, then try again. You still have potions, and you gained EXP.

### Step 6: Route 22 to the Route 23 gate

- Use waypoints: (31,6), then toward (18,6).
- The gate door is around (8,5) or (8,6). Use **WARP LIST** to get the exact door. Do not guess.
- Store "Route22 gate door = (x,y)" once you have verified it.

### Step 7: Route 23

- Badge guards: press `A×8` to talk.
- If PATH CODE returns NO PATH on land, try SURF out of battle.

### Step 8: Victory Road (hypothesis: STRENGTH pushes boulders)

1. Activate STRENGTH: `START`, then POKéMON, then BLASTOISE, then STRENGTH.
2. Walk into the boulder and check `objects` to confirm it moved.
3. If it did, store "verified: strength push".
4. Add boulders to `block` when running PATH CODE.
5. Re-activate STRENGTH after a warp or battle.
6. Fight the trainers for EXP.

### Step 9: Indigo Plateau

1. Heal at the Center.
2. Sell junk if the bag is full.
3. Buy REVIVEs and more HYPER POTIONs with your remaining money.
4. Fight the Elite Four.

---

## Battle rules (at most 10 buttons per call)

### Verified

- **Reusing the last move:** `A×4` (or `A×5` through leftover text). The cursor remembers the last slot. Use UP or DOWN from that slot to pick a different move.
- **Switch prompt:** press `A` until YES/NO appears, then `DOWN,A`.
- **Wild battle (run):** try the whole sequence as one call: `["A","DOWN","RIGHT","A","A","A"]`. Check the screen afterwards. If you are still in battle, press `["DOWN","RIGHT","A","A","A"]`.

### Optional test (hypothesis)

Set START → OPTION → Battle Style = **SET** to remove the switch prompt. Try it once during calm overworld time and store the result.

### Move choice (do not deliberate beyond this table)

| Foe | Move |
|---|---|
| Rock, ground or fire types | SURF (1) |
| Fighting types | BUBBLEBEAM (3) |
| Water or ice types | STRENGTH (4) or BITE (2) |
| Psychic or ghost types | BITE (2) |
| Grass, Gyarados, dragon, flying, normal, or anything else | STRENGTH (4) |

### Healing thresholds (with HYPER POTIONs)

| Battle | Heal below |
|---|---|
| Wild | 40 HP |
| Trainer | 70 HP |
| Rival's Venusaur (or Venusaur is next) | 120 HP |
| Elite Four | 90 HP |

### Other battle sequences

| Situation | Press |
|---|---|
| Move-learn prompt | `A×3`, `B`, `A×3`. Never forget SURF, BITE, BUBBLEBEAM or STRENGTH. |
| Blastoise faints and only Weedle or Paras are left | Send one out and repeat `A×6` until the blackout. Then run WARP LIST. |

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue or trainer speech | `A×8` |
| Item received | `A,A,B×4` |
| Foe fainted, EXP or level-up text | `A×6` |
| Victory | `A×10`, then `B×8` |
| Bag full / "No room" | `B×4`, then sell or toss junk |

---

## General turn rules

1. After pressing a chunk, the next call is **PATH CODE**. The exception is when you are surfing or walking a straight, open line you already know; then just press the next `UP×10` and so on.
2. **When a battle or dialog starts, the next call is `press_buttons`.**
3. Your position is the `Coords` in the state text. Never use screenshot pixels.
4. **If the same failure happens 3 times, change something:** the target, the block list, the direction, or the method.
5. **When the location changes or you black out:** run WARP LIST, then PATH CODE.

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle | Attack with the move from the table |
| In dialog or a text box | `A×6` |
| Overworld | PATH CODE to the current target with `n:8` |
| Surfing in open water | Press 8–10 presses toward the target |
| Just warped or woke up | WARP LIST |
| Chunk stopped early with no battle | Add the first missed tile to `block`, then PATH CODE |
| NO PATH | Target a tile 8–12 tiles closer. Consider water, ledges or trees. |
| Menu you don't need | `["B","B","B"]` |

---

## PATH CODE (`run_code`), the main navigation tool

**Args:** `{'x':X,'y':Y,'block':[[x,y],...],'n':8}`
- `'warps_ok':True` allows the path to use doors and warp pads.
- `'sx'` and `'sy'` set a different start tile.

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

- On land, add `W` tiles to `block` unless you are surfing.
- The target tile is always accepted. For an NPC or a clerk, target the tile you will stand on, then turn to face them.
- A trainer may interrupt a chunk. If that happens, switch to text batching.

**The skill library does not accept changes. Do not add or update skills.**

## Other tools

**WARP LIST (`run_code`):**
```python
d=tools['get_map_data']()
result=[(i+1,w['x'],w['y'],w.get('dest_map')) for i,w in enumerate(d.get('warps',[]))]
```

**BAG ACTIONS:**
1. Press `START`, then ITEM, then `A`.
2. Press DOWN (slot − 1) times, then `A`.
3. **USE:** `A`, then `A` on BLASTOISE, then `A×4`, then `B×3`.
4. **TOSS:**
   - Press `DOWN,A`, then set the quantity to the full stack.
   - Press `A,A`, then `B×3`.
   - Never toss HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.

**Mart:** face the clerk and press `A`, then choose BUY. Select the item, set the quantity with UP, press `A`, then `A` on YES. Selling junk works the same way through SELL.

**Pokémon Center:** `UP×4, A×8`, then `A×5, B×5`. This also restores PP. A blackout sends you to the last Center you used.

## Verified lessons

- **CUT:** face the tree, press `START`, then POKéMON, then PARAS, then `A×4`, then `B,B`.
- The START menu and the move cursor both remember their last position. Read where the ▶ is before pressing `A`.
- Ledges break long paths. Use waypoints.
- A full bag blocks purchases and gifts. Sell junk stacks first. POKé BALLs sell for $100 each.
- Beaten trainers block the tile they stand on.
- **Known routes:**
  - Viridian ↔ Route 22: the west edge of Viridian at (0,17).
  - Viridian ↔ Pallet: Viridian (20,35), Route 1, Pallet (10,1).
  - Cinnabar ↔ Pallet: Cinnabar north edge (11,0), then Route 21. Surf from (11,88) north up column x=11 to about y=15, then column x=7 to the north edge.

## Knowledge management

Each memory write takes one turn. Write only during calm overworld moments, and never store the same fact twice.

Store these next, **one per turn**:
1. Cinnabar Mart facts (see Step 2).
2. "verified: rival on Route 22 must be beaten; Venusaur needs ~120 HP Blastoise"
3. "verified: switch prompt = A until YES/NO, then DOWN,A"
4. The HYPER POTION bag slot.
5. The Route 22 gate door.
6. "verified: STRENGTH push"

*This block is updated over time by the evolution loop.*
