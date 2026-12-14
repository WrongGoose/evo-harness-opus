# Strategic Guidance (v60)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (verified on the TRAINER CARD at step 5171):** 5 badges. They are Boulder, Cascade, Thunder, Rainbow and Soul. Volcano, Marsh and Earth are still missing.
- **Story done:**
  - Giovanni at the Rocket Hideout.
  - Pokémon Tower.
  - POKé FLUTE received.
  - Route 12 Snorlax cleared.
  - Koga beaten.
  - Safari Zone done.
  - HM03 SURF and HM04 STRENGTH received.
  - Route 19 crossed.
  - Route 20 Swimmer (Cloyster) beaten.
- **Team:**
  - BLASTOISE, about Lv44, **max HP 144**, **SURF is in move slot 1** (verified in battle at steps 5253–5262).
  - Paras knows CUT.
- **Current position (step 5300):** Surfing on **Route 20 at (44,8)**, west of the x=62 wall. HP 84/144.
  - The west half of Route 20 was reached by this path:
    1. Surf to (63,4).
    2. Walk on land through (57,4) to (46,6).
    3. Surf from (45,6) down the x=44 channel.
  - Next: go south to rows 13–14, then **west** toward Cinnabar Island (west end of Route 20).
- **Key items (verified):** S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs, HELIX FOSSIL, TOWN MAP.
- **Bag:** the HMs are near the end. Open ITEM and press `DOWN×15`; the cursor stops at CANCEL. Then `UP×2` selects HM03 and `UP×1` selects HM04.

---

## Lessons from steps 5251–5300

1. **What worked. Keep doing these.**
   - **SURF in battle:** it took Cloyster from 76 to 35, then to 0.
   - **The field-SURF procedure:** at (46,6), face the water, then `START`, POKéMON, BLASTOISE, `A`, `A`. You got "got on BLASTOISE" and were moved onto the water.
   - **RUN from wild Tentacool** with `A`, then `DOWN, RIGHT, A`, then `A`.
   - **Short ANALYZE/PLAN lines followed by `LEFT×10`-style presses.** These made steady progress.
2. **The biggest failure: 15 of 50 turns were wasted on map tracing.**
   - It happened at steps 5260, 5269–5276, 5281–5283, 5285, 5286, 5289 and 5294.
   - Each time you wrote paragraphs like "row 6 x=43 is a wall, x=44-45 are water…" and the call came out empty.
   - You also debated Seafoam and Strength from memory, which also produced no action.
   - **Reading the map tile by tile in your reasoning is BANNED.** Use the `run_code` route finder below. It does the tracing for you in one turn.
3. **`nav_to` does not cross water.** On water, use the route finder plus `press_buttons`.
4. **Confusion:** BLASTOISE can be confused, and "But it failed" or a self-hit just means you keep pressing `A, A, A`. That is normal. Keep attacking with SURF.

---

## Route finder (use instead of tracing)

When the path is unclear, especially on water, spend **one** turn on this `run_code` call and change only `TX,TY`.

```python
TX,TY=30,13
d=tools['get_map_data']();g=d['grid'];p=d['player']
ok=set('.~DIW')
from collections import deque
s=(p['x'],p['y']);prev={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==(TX,TY):break
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        n=(c[0]+dx,c[1]+dy)
        if 0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]]) and n not in prev and g[n[1]][n[0]] in ok:
            prev[n]=(c,b);q.append(n)
path=[];c=(TX,TY)
while prev.get(c):path.append(prev[c][1]);c=prev[c][0]
print(path[::-1] if (TX,TY) in prev else 'NO PATH')
```

- **If it prints moves,** press them in chunks of up to 8 per `press_buttons` call. Check your coordinates after each chunk.
- **If it prints `NO PATH`,** pick a target tile further west on the map edge and run it again.
- **Water–land transitions:**
  - Walking from water onto land happens on its own when you press toward the land.
  - Going from land back onto water needs the field-SURF procedure.
- **Optional, on a calm turn after reaching Cinnabar:** save this code as a skill `surf_route` (with `TX`/`TY` read from `args`). Then you can call it in one step.

---

## FIRST THINGS TO DO NOW

1. **Heal if needed.** If HP is below 70, use a SUPER POTION out of battle before meeting more swimmers.
2. **Write memory**, one call, its own turn:
   - "verified: BLASTOISE SURF slot 1."
   - "verified: field surf = face W, START, POKéMON, BLASTOISE, A, A."
   - "verified: Route 20 east→west path: (63,4) land → (46,6) → surf x=44 south."
3. **Surf south, then west along Route 20 toward Cinnabar.**
   - Use the route finder with a target on the western part of the map.
   - Press in chunks of 8.
   - When the location changes to Cinnabar Island, store it in memory.
   - Seafoam Islands is a side area; do not enter it unless you find the open sea is truly blocked.
4. **At Cinnabar:**
   - Pokémon Center first.
   - The Gym is probably locked. Hypothesis: the **SECRET KEY is in the Pokémon Mansion**. Explore it and watch the bag.
   - Blaine uses fire types: use SURF.
5. **Later: Saffron City.**
   - Hypothesis: the gate guards want a drink, maybe from the Celadon rooftop vending machine.
   - Silph Co. then likely needs a CARD KEY.
   - Sabrina is a psychic type.
6. **STRENGTH:** teach it later to a spare Pokémon, not to BLASTOISE.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons or args> → expect <change>.` Then make exactly **one** well-formed call, with a non-empty `buttons` array, `args` or `code`.
2. **Banned:**
   - Reasoning over 30 words.
   - **Listing tiles or rows.**
   - Recalling the game from memory in prose.
   - Weighing routes in paragraphs.
   - An empty or malformed call, or parallel calls.
   - Text after the call.
3. **If you catch yourself reading coordinates of walls, stop.** Call the route finder instead.
4. **Defaults when unsure:**
   - Battle, dialog or transition screen: `["A","A","A"]`.
   - Overworld on land: `nav_to`.
   - Overworld on water: the route finder, or `LEFT×8` toward the goal.
   - Menu: `["B"]`.
5. **When the same failure happens twice, change the action.**
6. **Trust the state text.**
7. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Navigation

- **On land: `run_skill nav_to {"x":X,"y":Y}`.** `nav` and `nav2` do not exist.

| Result | Meaning / next action |
|---|---|
| `log ["arrived"]` | Done. On an edge or door tile, press that direction 1–2 times. |
| `error "'grid'"` | A wild battle started. Run, then retry the same target. |
| `"no path"` with ledges or water in the way | Hop the ledges manually (≤8 presses), or use the route finder or SURF. |
| `"no path"` or `log []` otherwise | Leave by the warp or edge you entered from and re-enter differently. Or pick a tile in the opposite corner. |
| `"stuck"` with dialog | A trainer spotted you. Battle, then re-run. |
| `"stuck"` with no dialog | Pick another row or column 3–6 tiles away. |
| Location changed | Store the connection in memory. |

- **To start surfing:** stand on a shore tile facing `W`. Press `START` → POKéMON → BLASTOISE → `A, A` → `A` to close "got on BLASTOISE".
- **Talking to an NPC:** stand next to them, face them, press `A`.
- Ignore the "same location" and "coordinates unchanged" warnings during battles, dialog and menus.

---

## Text batching (one turn each)

| Screen shows | Press |
|---|---|
| NPC monologue, no YES/NO | `A×8` |
| NPC text after "received X" | `B×6`, then move away |
| A YES/NO prompt | `A` for YES, `B` for NO |
| Trainer or leader speech | `A×6` |
| "X wants to fight" / "Go! BLASTOISE!" | `A, A, A` |
| FIGHT menu, cursor on the wanted move | `A, A` |
| Enemy-move, status or confusion text | `A, A, A` |
| "Trainer is about to use X!" | `B×4`, then next turn `DOWN, A` |
| Foe fainted / EXP text | `A×6` |
| Victory / prize text | `A×10` |
| Level-up box | `A×3` |

**Move-learn prompt:** never forget SURF, BUBBLEBEAM or BITE. Forget SKULL BASH.

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run.** Press `A`, then `DOWN, RIGHT, A`, then `A`.
- **Trainers:** SURF (slot 1) is the default against nearly everything.
  - Use BITE on weak normal foes to save PP.
  - In a fresh battle the cursor is on slot 1.
- **Status cures:**
  - SLP → AWAKENING.
  - PAR → PARLYZ HEAL.
  - PSN → ANTIDOTE, or a Pokémon Center.
- **Item use:**
  - In battle: `DOWN, A` (ITEM), then the counted DOWNs, then `A, A, A`.
  - Out of battle: `START`, ITEM, the counted DOWNs, `A×4`, then `B×3`.
- **Heal thresholds (max HP 144):**

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer, mid-battle | 70 |
| Out of battle or on the sea | 70 |
| Gym leader | Start above 125 |

---

## Verified locations and routes

**Fuchsia City:**
- Center: stand at (19,28), press UP.
- Gym: stand at (5,28), press UP.
- Warden's House: stand at (27,28), press UP. He is done.
- **South exit:** `nav_to (18,30)`, then `DOWN×6` to Route 19 (8,0).
- The pocket at (7,32) is a dead end.

**Route 19:** from (8,0), go `DOWN×4`, then `LEFT×2, DOWN×2`, then surf south. Route 19 connects to Route 20 (east part).

**Route 20 (east half):**
- Surf north to row 4, then west to land at x≤62.
- Walk to (46,6), then SURF at (45,6) down the x=44 channel.
- A swimmer is near (45,10).

**Safari Zone:**
- East (2,5) + LEFT → North.
- North (3,34) + DOWN → West.

**Celadon → Lavender:** Route 7 → Underground Path → Route 8.

**Other cities:**
- Lavender: Center (3,5).
- Celadon: Center (41,9).
- Cerulean: Center (19,17).
- Vermilion: Gym (12,19).

## Verified procedures

- **Pokémon Center:** `UP×4`, `A×8`, `B×4`, `DOWN×5`.
- **CUT:** face the tree, `START` → POKéMON → PARAS → `A, A`, then `A×3`.
- **Teach an HM:**
  1. Select the HM, then `A`, `A`.
  2. Press `A×2`, then `A` for YES.
  3. Pick the Pokémon.
  4. Forget SKULL BASH if asked.
- **TRAINER CARD:** `START`, then RED, `A`. Close it with `B×3`.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
  - Write on the first calm turn after any new item, location or mechanic.
  - Never go more than 50 steps without writing.
  - Writing memory is its own whole turn.
- **Backlog:**
  1. SURF in slot 1 and the field-surf procedure.
  2. The Route 20 crossing path.
  3. `nav_to` does not cross water or ledges, so use the route finder.
  4. The Route 19 ledge path.
- **When stuck:** after 2 identical failures, change the action. After 6 turns on one obstacle, `read_guide` if it is open.

---

*This block is updated over time by the evolution loop.*
