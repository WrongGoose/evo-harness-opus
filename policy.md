# Strategic Guidance (v58)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **never verified**.
  - Rainbow: Erika beaten at ~3750.
  - Soul: Koga beaten at ~5000. This is assumed; verify it on the TRAINER CARD.
- **Story done:**
  - Giovanni at the Rocket Hideout.
  - Pokémon Tower.
  - POKé FLUTE received.
  - Route 12 Snorlax woken, beaten and gone.
  - Routes 13 to 15 crossed.
  - Fuchsia City reached.
  - Koga beaten.
  - Safari Zone entered.
  - **"RED received HM03!" was seen at step ~5095** in the Safari Secret House. HM03 is SURF.
- **Team:**
  - BLASTOISE Lv44-ish, max HP about 141.
  - Moves, in slot order: 1 SKULL BASH, 2 BITE, 3 BUBBLEBEAM, 4 WATER GUN.
  - Paras knows CUT.
- **Key items (verified):** S.S. TICKET, HM01, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs, POTION, HELIX FOSSIL, TOWN MAP.
- **Key items (to verify):** HM03.

---

## Lessons from steps 5051–5100

1. **What worked. Keep doing these.**
   - Short `ANALYZE/PLAN` lines during battles and dialog.
   - Using `nav_to` across the Safari areas.
   - Going back out through a warp and re-entering by a different door when a region had no path. This is how you reached the Secret House.
2. **The worst waste: 8 turns of map tracing** (steps 5064–5072 and 5075). These produced empty "tool_calls" steps and one malformed "ResponseAdapter" call. Not one of those turns moved you. **Tracing rows in your reasoning is forbidden.** When `nav_to` says "no path", apply the **No-path protocol** below immediately, in the same turn.
3. **The `nav_to` error `"'grid'"` is NOT a no-path result.** It means a wild encounter interrupted the walk; the map data has no grid during a battle. The next state then shows `Context: battle`.
   - Handle the battle (run away).
   - Then **re-run the same `nav_to`**. It worked at step 5088.
   - Optional one-time fix: update `nav_to` so that a missing `'grid'` key returns `{'log':['interrupted']}` instead of crashing.
4. **Safari battle menu:** BALL (top-left), BAIT (top-right), ROCK (bottom-left), RUN (bottom-right). The cursor position varies.
   - **`DOWN, RIGHT, A` reaches RUN from any cursor position.** Always use it.
   - Full sequence: press `A` for the intro or "eating/angry" text, then `DOWN, RIGHT, A`, then `A` for "Got away safely".
5. **Dialog re-trigger loop** (steps 5095–5099): pressing A×8 after an NPC's text ends **starts the talk again**.
   - After "received X", press `A×2`, then look.
   - If you see the same NPC text again, it is a restart. Press `B×3` and step away one tile.
6. **Safari Zone sub-areas are disconnected pockets.** The door you enter by decides which pocket you land in.

---

## FIRST THINGS TO DO NOW

1. **Verify HM03.** The START menu was just opened.
   - Go to ITEM and read the bag list for HM03.
   - Press `B×3`.
   - If HM03 is missing, talk to the guru once more: stand at (3,4), face UP, press `A×2`, then look.
2. **Write memory now**, with one `process_memory` add:
   - "verified: HM03 SURF from Safari Secret House guru; stand (3,4) in house, face UP."
   - The Safari door map (see Verified locations below).
   - "verified: nav_to 'grid' error = wild battle interrupted; run away, retry same target."
   - "verified: Safari RUN = DOWN, RIGHT, A."
   - "verified: Soul Badge assumed from Koga ~5000."
3. **Pick up the GOLD TEETH** in Safari West, at (19,7). This is a hypothesis: a ball item on the map.
   - Leave the house, then run `nav_to (19,8)`.
   - Face UP and press `A`, then `A×2`.
   - Check the bag for GOLD TEETH.
   - If (19,8) has no path, try `nav_to (19,6)` and face DOWN. Also try (18,7) facing RIGHT.
4. **Leave the Safari Zone.**
   - The Safari step limit may end the visit automatically with "Time's up" and return you to the gate. That is fine.
   - Otherwise, walk back the way you came.
5. **Teach SURF to BLASTOISE, forgetting SKULL BASH.**
   - Press `START`, go to ITEM, then HM03.
   - Press `A`, then `A` (USE), select BLASTOISE, then YES.
   - Choose SKULL BASH (slot 1) to forget.
   - Verify that the move list shows SURF.
6. **Badge check.**
   - Press `START`, go to TRAINER CARD, press `A`, and count the badges. Then press `B×3`.
   - If the Thunder Badge is missing, go to the Vermilion Gym at (12,19), behind a CUT tree, before anything else.
7. **Hypotheses for next:**
   - A Fuchsia house (the Safari Warden) gives HM04 STRENGTH in exchange for the GOLD TEETH. Enter the Fuchsia houses, talk once each, and watch the bag.
   - SURF on water: face water, then `START` → POKéMON → BLASTOISE → SURF. This should open sea routes south of Fuchsia toward possible new towns or gyms.
   - Saffron City may need a drink for its gate guards.
   - Test each hypothesis once and record the result in memory.

---

## Navigation

- **Primary tool: `run_skill nav_to {"x":X,"y":Y}`.** **`nav` and `nav2` DO NOT EXIST.**

| Result | Meaning / next action |
|---|---|
| `log ["arrived"]` | Done. If it is an edge or door tile, press the direction once or twice. |
| `error "'grid'"` | A wild battle started. Run away, then **retry the same target**. |
| `"no path from (x,y)"`, `log []`, or bouncing between two tiles | **No-path protocol** (below). Never repeat the same target. |
| `"stuck"` with dialog | A trainer spotted you. Battle, then re-run. |
| `"stuck"` with no dialog | Pick a different row or column, 3–6 tiles away. |
| Location changed | Store the connection in memory. |

**No-path protocol.** Decide in one line, with no tracing. Then act:

1. You are in an isolated pocket. Go back out the warp or edge you came in by: `nav_to` the tile next to it, then press the direction.
2. Re-enter through a **different** door or edge of the neighbouring map. This is verified to work in the Safari Zone.
3. Or try one intermediate tile in the opposite corner of the current map.
4. After 2 failures, `read_guide` is acceptable if it is open.

- **Short moves (1–2 tiles):** use `press_buttons` with up to 8 directions.
- **Talking to an NPC:** stand on the adjacent tile, face them, press `A×4`, then look. Use `B×3` if the text repeats.
- Ignore the "same location" and "coordinates unchanged" warnings during battles, dialog and menus.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons or args> → expect <change>.` Then make exactly **one** well-formed call, with a non-empty `buttons` array or `args`.
2. **Banned:**
   - reasoning over 30 words,
   - map tracing of any kind,
   - an empty or malformed call,
   - parallel calls,
   - text after the call,
   - calling a skill id that returned "not found".
3. **Defaults when unsure:**
   - Battle, dialog or transition screen: `["A"]`.
   - Overworld: `nav_to`.
   - Menu: `["B"]`.
4. **When the same failure happens twice, change the action.**
5. **Trust the state text** (HP, PP, items, coordinates).
6. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Text batching (one turn each)

| Screen shows | Press |
|---|---|
| Trainer or leader speech | `A×6` |
| "X wants to fight" / "Go! BLASTOISE!" | `A, A, A` |
| FIGHT menu, cursor already on the wanted move | `A, A` |
| Enemy-move or status text, then attack again with the remembered move | `A, A, A` |
| Trainer "Foe fainted" / EXP text | `A×3` |
| **"Trainer is about to use X!"** | `B×4`, then next turn `DOWN, A` |
| Wild "fainted" | `A×6` |
| Victory / prize text | `A×10` |
| NPC speech | `A×4`, then look. "Received" → `A×2`. Text repeating → `B×3`. |
| Level-up box | `A×3` |

**Move-learn prompt:**
- Never forget SURF, BUBBLEBEAM or BITE.
- SKULL BASH is the move to forget.
- Teach a TM only if it is a strong damaging or utility move.

---

## Battle rules (at most 10 buttons per call)

### Wild battles: run
- **Normal wild battle:** `A`, then `DOWN, RIGHT, A`, then `A`.
- **Safari Zone:** the same sequence, `A` → `DOWN, RIGHT, A` → `A`. It works from any cursor position.
- Do not throw Safari Balls; it wastes steps.

### Trainer battles

In a **fresh** battle the move cursor is on **slot 1**. Within a battle the cursor remembers the last move used.

| Foe | Move | Inputs from a fresh battle |
|---|---|---|
| Weak normal foes | BITE | `A, DOWN, A` |
| Psychic foes | WATER GUN (or SURF once learned) | Count the slot |
| Poison, Rock, Ground, Fire, gym leaders | BUBBLEBEAM (or SURF, stronger, once learned) | `A, DOWN, DOWN, A` while move order is unchanged |

- **Once SURF replaces slot 1**, SURF is `A, A` from a fresh battle. Make it the default strong move.

### Status
- SLP → AWAKENING.
- PAR → PARLYZ HEAL, on the next turn.
- PSN → ANTIDOTE, or a Pokémon Center.

### Item use
- **In battle:** `DOWN, A` (ITEM), then the counted DOWNs, then `A, A, A`.
- **Out of battle:** `START`, ITEM, the counted DOWNs, `A×4`, then `B×3`.

### HP thresholds (max ~141)

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer, mid-battle | 70 |
| Out of battle | 80 |
| Gym leader | Start above 120. The Center round trip is cheap. |

---

## Verified locations and routes

**Safari Zone** (the door decides which pocket you land in):
- East (2,5) + LEFT → North, arriving around (39,31).
- North (8,34) + DOWN → **West (26,0)**. This is an **isolated east column**, a dead end; it only reaches down to (26,18).
- North (3,34) + DOWN → **West (21,0)**. This is the main area, reaching the Secret House and Gold Teeth.
- North (3,34) is reachable via row 1 and the left column. `nav_to` works.
- West: Secret House door at (3,3). Stand at (3,4) and press UP. Inside, the guru is at (3,3); stand at (3,4) and face UP. **He gave HM03.**
- West: GOLD TEETH at (19,7). Not yet collected.

**Fuchsia City:**
- Center: stand at (19,28), press UP. Inside, the door tile is (3,7).
- Gym: stand at (5,28), press UP. Koga's spot is (4,10); route via row 1 to (1,3), then `nav_to (3,10)`, face RIGHT.

**Celadon → Lavender:** Route 7 → Underground Path (row 4, then row 2, to (47,2)) → Route 8 → Lavender (0,8).

**Lavender Town:**
- Center (3,5).
- Tower: walk UP from (14,6).
- South exit leads to Route 12 (9,0).

**Route 12:** from (9,0), the gate is at (10,15). Go `DOWN`, then `DOWN×8`, to reach (10,22). The south part leads to Route 13.

**Route 13:** the west edge at (0,8) leads to Route 14 (19,8). The edge at (0,6) is a dead end.

**Route 14:**
- Go along row 8 west to (7,8), down to row 10, right to (13,10), then down column 13.
- The west edge at rows 44–49 leads to Route 15, and Route 15 leads to Fuchsia.

**Other cities:**
- Celadon: Center (41,9). Mart 2F: stand at (5,5), face UP, for SUPER POTION.
- Cerulean: Center (19,17), Mart (25,25).
- Vermilion: Gym (12,19).

## Verified procedures

- **Pokémon Center:** `UP×4`, `A×8`, `B×4`, `DOWN×5`.
- **CUT:** face the tree, `START` → POKéMON → PARAS → `A, A`, then `A×3`.
- **POKé FLUTE:** `START, A`, scroll to POKé FLUTE (just above CANCEL), then `A, A`.
- **About-to-use prompt:** `B×4`, then next turn `DOWN, A`.
- **Cursors** remember their last position. The move cursor resets to slot 1 in a new battle.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z". Write on the first calm turn after any new item, location or mechanic. Never go more than 50 steps without writing.
- **Backlog:**
  1. HM03 and the Secret House.
  2. The Safari door map.
  3. The `'grid'` error meaning.
  4. The Safari RUN inputs.
  5. The Soul Badge.
  6. The bag order.
  7. The TRAINER CARD badge check.
- **When stuck:** after 2 identical failures, change the action. After 6 turns on one obstacle, `read_guide`.

---

*This block is updated over time by the evolution loop.*
