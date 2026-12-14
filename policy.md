# Strategic Guidance (v85)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (8 of 8):** Boulder, Cascade, Thunder, Rainbow, Soul, Marsh, Volcano, **Earth**.
  - You won Earth at step 7797. The memory `earth_badge` is stored. **Do not write it again.**
- **Story done:** Rocket Hideout, Pokémon Tower, Snorlax, Silph Co., Mansion, all 8 gyms.
- **Position at step 7800:** ViridianGym (2,2), HP about 157. The battle is over and you are in the overworld.
- **Team:**
  - BLASTOISE, about Lv55. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
  - **SURF PP is nearly 0 (about 3 left).** Heal at a Center before any long fight.
  - Paras knows CUT.
- **Bag:** FULL. TM27 from Giovanni was lost because there was no room.
  - **Before the League, toss junk** (BAG ACTIONS) so you have room to buy healing items.

---

## Immediate plan (one call per turn)

1. **Leave the gym.**
   - Run WARP LIST, then PATH CODE to the exit warp with `'warps_ok':True,'n':2`.
   - The gym still has invisible arrow tiles. If `Coords` ≠ `chunk_end` and there was no battle, block the first missed tile and rerun PATH CODE.
   - Your entry route used row 4 west to (2,4) and then UP. Reversing it, (2,4) → east along row 4, is a good first target.
   - Never count pixels. Never spend a turn thinking without a tool call.
2. **Heal at the Viridian Pokémon Center.**
   - When you reach Viridian City, run WARP LIST and pick the Center door.
   - Heal with `UP×4, A×8`, then `A×5, B×5`.
   - Store the Center coordinates in one memory write.
   - Healing restores SURF PP. Confirm this in the battle move menu later.
3. **Optional, but cheap:** buy SUPER or HYPER POTIONs at the Viridian Mart if money allows. Toss junk first to make room.
4. **Head west to Route 22, then north to Route 23.**
   - A rival battle may happen on Route 22. Use SURF on rock/ground foes and BUBBLEBEAM or BITE on others.
   - Route 23 has badge-check guards. Talk with `A×8`. You have all 8 badges, so they should let you pass.
   - **Hypothesis:** Route 23 has water. If PATH CODE gives NO PATH on land, target a water tile next to you and use SURF out of battle.
5. **Victory Road. Hypothesis:** boulders block the way and must be pushed with STRENGTH.
   - Activate STRENGTH: `START` → POKéMON → BLASTOISE → STRENGTH (`A`, read the menu, select it).
   - Then walk into the boulder. It should move one tile per push.
   - Verify by watching the boulder's position change in `objects`, then store "verified: strength push".
   - Boulders probably show as objects or `N`. Exclude them from PATH CODE by putting them in `block`.
   - Boulders may need to go onto floor switches to open the way. Note any switch tiles you see.
   - Using STRENGTH again may be needed after a warp or a battle.
6. **Indigo Plateau.**
   - Heal at the Center there.
   - Buy healing items (HYPER POTION, FULL RESTORE, REVIVE) with the free bag slots.
   - Only then talk to the Elite Four gate.

**Level concern:** one Lv55 Blastoise is thin for the Elite Four.
- Fight every trainer in Victory Road for EXP.
- Use RARE CANDY (BAG ACTIONS) on BLASTOISE if you have any.
- If you lose to the Elite Four, you wake at the Plateau Center. Grind in Victory Road, then retry.

---

## Battle rules (at most 10 buttons per call)

**Verified this run:**
- `A×4` reuses the remembered move. SURF one-shot all of Giovanni's Pokémon.
- **Opponent switch prompt** ("about to use X" → "Will RED change?"): this took 3 calls each time. Use **one call: `["A","B","B","B"]`**. Extra B presses on the battle menu are harmless.
- After a foe faints, press `A×6`, then handle the switch prompt as above.

**Move choice:**

| Foe | Move |
|---|---|
| Rock, ground or fire types (Bruno's Onix, Aerodactyl, Arcanine, Rhydon) | SURF (1) |
| Fighting types | BUBBLEBEAM (3) to save SURF |
| Water or ice types (Lorelei: Dewgong, Cloyster, Slowbro, Lapras) | STRENGTH (4) or BITE (2) |
| Psychic or ghost types (Jynx, Agatha's Gengar line) | BITE (2) |
| Gyarados, dragons | STRENGTH (4) |
| Grass | STRENGTH (4), with BITE (2) as the backup |

**Wild battles: run** with `["A"]` → `["DOWN","RIGHT","A"]` → `["A","A"]`.

**Changing moves:**
1. Press `A` and read the ▶.
2. In **one** call, press UP or DOWN to the move, then `A×4`.

**Move-learn prompt:** `A×3`, `B`, `A×3`. Never forget SURF, BITE, BUBBLEBEAM or STRENGTH.

**Heal thresholds:**

| Situation | Heal below |
|---|---|
| Wild battle | 40 HP |
| Trainer | 70 HP |
| Elite Four | 90 HP |

To heal in battle: `DOWN,A`, the counted DOWNs, then `A×3`.

**If you black out:** you wake at the last Center. Store its coordinates and walk back.

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| Item or TM received | `A,A,B×4` |
| Trainer speech | `A×6` |
| Foe fainted / EXP text | `A×6` |
| Opponent switch prompt | `A,B,B,B` |
| Victory text | `A×10`, then `B×8` |
| "No room" or bag-full text | `B×4`, then toss junk later |

---

## General turn rules

1. **After pressing a chunk, the next call is ALWAYS PATH CODE.** Use at most one sentence.
2. **When a battle or dialog starts, the next call is ALWAYS `press_buttons`.**
3. Your position is the `Coords` in the state text. **Never use screenshot pixels for coordinates.**
4. **Reasoning is at most 2 sentences** in the form `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make **exactly one tool call, never zero.**
   - Steps 7772 and 7794 produced empty or garbled turns. Always emit a real call.
5. **Press chunks exactly as returned.**
6. **If the same failure happens 3 times, change something:** the target, the block list, the approach direction, or the method (for example SURF or STRENGTH).
7. **Location just changed:** run WARP LIST, then PATH CODE toward the exit in your plan's direction.

## Defaults when unsure

| Situation | Default action |
|---|---|
| Previous turn empty / you are deliberating | PATH CODE to the current target, `n:8` (`n:2` inside ViridianGym) |
| Just pressed a chunk | PATH CODE |
| Chunk ended off `chunk_end`, no battle | Add the first missed path tile to `block`, then PATH CODE |
| NO PATH | Pick a nearer target. Consider water (SURF), boulders (STRENGTH), trees (CUT) or ledges |
| Menu you don't need | `["B","B","B"]` |

---

## PATH CODE (`run_code`), the main navigation tool

**Args:** `{'x':X,'y':Y,'block':[[x,y],...],'n':8}`.
- `'warps_ok':True` allows stepping onto pads and doors.
- `'sx','sy'` searches from another start tile. This is REACH CHECK.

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
- **On land,** add every `W` tile on the route to `block` if the path crosses water you can't surf yet.
- **While surfing,** water is fine.
- **The target tile is always accepted.** For an NPC, target the stand tile and then face the NPC.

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
   - Junk you can toss: extra balls, repels, escape ropes beyond 1, and unneeded TMs.

**Pokémon Center:** `UP×4, A×8`, then `A×5, B×5`.

## Verified lessons

- **Viridian Gym:**
  - Arrow tiles are invisible and only `Coords` differences reveal them.
  - Probing with `n:2` plus blocking missed tiles reached Giovanni via row 4 → (2,4) → UP to (2,2).
  - Pixel analysis wasted 15 turns.
- **Giovanni:** SURF one-shot Rhyhorn, Dugtrio, Nidoqueen, Nidoking and Rhydon.
- **A full bag loses gifts** (TM27 was lost). Keep 2 or more free slots before key events.
- **Beaten trainers** block their tile.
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

- Memory writes take one turn each. Do them only in calm overworld moments, and **never repeat a stored fact**.
- **To store next, one each, when verified:**
  - the Viridian Center coordinates,
  - the Route 22 → 23 gate location,
  - "verified: STRENGTH push" (exact button sequence),
  - Victory Road floor layout and switch tiles,
  - the Indigo Plateau Center and Mart.

*This block is updated over time by the evolution loop.*
