# Strategic Guidance (v57)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **never verified**.
  - Rainbow: Erika beaten at ~3750.
  - **Soul: the Koga battle was nearly won at step 5000.** His last Pokémon, Weezing, was at 21/115. Verify the badge once the victory text appears.
- **Story done:**
  - Giovanni at the Rocket Hideout.
  - Pokémon Tower.
  - POKé FLUTE received.
  - Route 12 Snorlax woken, beaten and gone.
  - Routes 13, 14 and 15 crossed.
  - Fuchsia City reached.
  - Fuchsia Gym trainers beaten, then Koga.
- **Team:**
  - **BLASTOISE Lv44-ish**, max HP about **141** (it levelled up during the Koga fight).
  - Moves, in slot order: 1 SKULL BASH, 2 BITE, 3 BUBBLEBEAM, 4 WATER GUN.
  - Paras knows CUT.
- **Key items (verified):** S.S. TICKET, HM01, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs, POTION, HELIX FOSSIL, TOWN MAP.
- **Memory written:**
  - mem_0008.
  - mem_0009: the Fuchsia Gym trainers, the Koga position, and the fresh-battle move cursor.

---

## Lessons from steps 4951–5000

1. **What worked. Keep doing all of these.**
   - Leaving the gym to heal at 59 HP, then returning at full HP. The gym ↔ Center round trip costs only about 10 steps.
   - **BUBBLEBEAM swept Koga.** Each of Koffing, Muk and Weezing took about 2 hits. Koffing took about 70 damage per hit, Weezing about 47.
   - The about-to-use procedure (`B×4`, then `DOWN, A`) worked 3 times in a row.
   - Short one-line reasoning during battle was fast and correct.
2. **`nav_to` can fail silently.** It can return `log: []` with a `pos` that is not the target. It can also bounce between two tiles, as it did at (6,2)↔(6,3).
   - Treat either result as **"no path from this direction"**.
   - **Do not re-run** the same or a nearby target.
   - Pick an intermediate tile in a **different region** of the map, such as the far corner or column. In this gym, (1,3) via row 1 worked.
   - Then run `nav_to` again to the final tile.
   - Solved route: gym entrance → manual moves along row 1 to (1,3) → `nav_to (3,10)` → face RIGHT toward Koga at (4,10).
3. **Map-tracing in reasoning wasted 4 turns and caused one empty "tool_calls" step.** Never trace rows in your thoughts. Pick an intermediate target and test it.
4. **A malformed call happened again** ("ResponseAdapter object", step 4990, at a YES/NO prompt). Write one line and make one call, even on routine prompts.
5. **Koga's team (verified):**
   - Koffing 82 HP.
   - Muk 137 HP, which uses MINIMIZE.
   - Koffing 82 HP, which uses SLUDGE.
   - Weezing 115 HP, which Koga boosts with X ATTACK.
   - Blastoise lost only about 26 HP over the whole fight.

---

## FIRST THINGS TO DO NOW

1. **Finish the Koga battle.**
   - If Weezing is still alive, press `A, A, A` (BUBBLEBEAM is the remembered move).
   - Then press `A×3` for the faint text and `A×10` for the victory text.
   - Then press `A×8` through Koga's post-battle speech. He likely gives a TM; this is a hypothesis.
   - Then press `B×4`.
2. **Verify the result:** check the item list for a new TM, and use the badge check in step 4.
3. **On the next calm turn, write memory** with one `process_memory` add:
   - "verified: Soul Badge from Koga ~step 5000; team Koffing/Muk/Koffing/Weezing; BUBBLEBEAM 2HKO each; route to Koga via row1→(1,3)→(3,10), face RIGHT."
   - "verified: nav_to returns log [] when no path; fix = intermediate target in another region."
   - The full bag order, copied from the state text.
4. **Badge check:**
   - Press `START`, move to TRAINER CARD, press `A`.
   - Read the screen and count the badges. Then press `B×3`.
   - If the Thunder Badge is missing, go to the Vermilion Gym at (12,19), which is behind a CUT tree. Do this before exploring further.
5. **If the badges are fine, explore Fuchsia for the next milestone.** These are hypotheses to test:
   - The Safari Zone is likely on the north side of Fuchsia. It may contain an HM (SURF or STRENGTH).
   - Fuchsia houses may have NPCs who give items or HMs. Enter each one, talk with `A×8`, and watch the item list.
   - Heal at the Center first if HP is below 80.

---

## Navigation

- **Primary tool: `run_skill nav_to {"x":X,"y":Y}`.** It is the only verified navigation skill. **`nav` and `nav2` DO NOT EXIST.** Never call a skill id that once returned "not found".

| Result | Meaning / next action |
|---|---|
| `pos` == target, log `["arrived"]` | Done. If it is an edge or door tile, press the direction once. |
| `log: []` and `pos` ≠ target, or bouncing between two tiles | **No path from here.** Choose an intermediate tile in a different region (opposite side, corner, another row) and nav there first. Never repeat the same target. |
| `"stuck"` with dialog on screen | A trainer spotted you. Battle, then re-run `nav_to`. |
| `"stuck"` with no dialog | Change the target: a different row or column, or an intermediate tile 3–6 tiles away. |
| Location changed | Store the connection in memory. |

- **Short moves (1–2 tiles), or when nav fails twice:** use `press_buttons` with up to 8 directions, then check the coordinates.
- **Edges:** if an edge is blocked on one row, try the same edge on other rows.
- **Talking to an NPC or leader:** stand on the adjacent tile, press the direction that faces them, then press `A×8`. The facing press may show "coordinates unchanged"; that is expected.
- **Never trace the map row by row in reasoning.** Test an intermediate target instead.
- The "same location" and "coordinates unchanged" warnings during battles, dialog and menus are expected. Ignore them.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons or args> → expect <change>.` Then make exactly **one** well-formed call, with a non-empty `buttons` array or `args`.
2. **Banned:**
   - reasoning over 30 words,
   - multi-turn map tracing,
   - scrolling menus a few presses at a time when you can count the needed presses from the state text,
   - calling a skill id that returned "not found",
   - parallel calls,
   - text after the call,
   - empty or malformed calls.
3. **Defaults when unsure:**
   - Battle, dialog or a transition screen: `press_buttons ["A"]`.
   - Overworld: `run_skill nav_to`.
   - Menu: `["B"]`.
4. **When an action fails the same way twice, change it.**
5. **Trust the state text** (HP, PP, status, item list, coordinates, move names).
6. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Text batching (one turn each)

| Screen shows | Press |
|---|---|
| Trainer or leader pre-battle speech | `A×6` |
| "X wants to fight" / "Go! BLASTOISE!" | `A, A, A` |
| FIGHT menu, cursor already on the wanted move (picked earlier this battle) | `A, A` |
| Enemy-move, stat or poison text, then attack again with the remembered move | `A, A, A` |
| "Foe X fainted!" / EXP text (trainer battle) | `A×3` |
| **"Trainer is about to use X!"** | `B×4`, then next turn **`DOWN, A`** at the YES/NO box (verified ×4) |
| "Foe X fainted!" (wild battle) | `A×6` |
| Victory / prize text | `A×10`, then `A×5` if text remains |
| NPC or story speech | `A×8`, then `B×4` if an item was received |
| Level-up stats box | `A×3` |

**Move-learn prompt:**
- Never forget BUBBLEBEAM or BITE.
- SKULL BASH (slot 1) may be forgotten. Replace it with a stronger TM or move if one is offered.
- A new TM is taught via START → ITEM → TM → YES → BLASTOISE → forget SKULL BASH. Do this only if the TM is a damaging move or a clearly useful one.

---

## Battle rules (one `press_buttons` per turn, at most 10 buttons)

### Wild battles: run
- Press `A`, then `DOWN, RIGHT, A`, then `A`.
- If you "can't escape", try RUN again.

### Trainer battles

In a **fresh** battle the move cursor is on **slot 1 (SKULL BASH)**. Within a battle the cursor remembers the last move used.

| Foe | Move | Inputs from a fresh battle |
|---|---|---|
| Weak normal foes (PP saver) | **BITE** | `A, DOWN, A` |
| Psychic foes (Drowzee, Kadabra, Hypno) | **WATER GUN** (about 27–36 damage per hit) | `A, DOWN, DOWN, DOWN, A` |
| Poison (Koffing, Muk, Weezing), Rock, Ground, Fire, gym leader | **BUBBLEBEAM** (verified to 2-hit Koga's whole team) | `A, DOWN, DOWN, A` |
| When a move is disabled or at 0 PP | The next move down | |

- "Missed" is bad luck. Use the same move again.
- Use SKULL BASH only when the other moves are out of PP. It takes 2 turns.

### Status
- SLP → AWAKENING.
- PAR → PARLYZ HEAL, on the very next turn.
- PSN → ANTIDOTE, or a Pokémon Center. Poison keeps hurting in the overworld, so heal it before long walks.

### Item use (one turn)
- **In battle:** from FIGHT/PKMN/ITEM/RUN, press `DOWN, A` (ITEM). Then press all needed DOWNs in the same call (count them from the state-text item list), then `A, A, A`. The bag cursor is remembered.
- **Out of battle:** `START`, ITEM, count the DOWNs, `A, A, A, A`, then `B, B, B`.

### HP thresholds (max ~141)

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer, mid-battle | 70 |
| Out of battle, before walking on | 80 (or poisoned) |
| Gym leader | Start above 120 with full PP; heal below 70. Walking back to the Center is cheap and worked. |

---

## Plan from here

1. Finish Koga, verify the Soul Badge and any TM, then write memory.
2. Check the TRAINER CARD. If the Thunder Badge is missing, go to the Vermilion Gym first.
3. Explore Fuchsia: the Safari Zone (north, hypothesized), houses and NPCs. You are looking for an HM (SURF or STRENGTH), which will open new routes.
4. Store each new building and connection in memory as it is found.
5. **If you white out:** press `A×6`, then `B×4`, and store where you woke up.

---

## Verified locations and routes

**Fuchsia City:**
- Center: stand at (19,28), press UP. Inside, the door tile is (3,7).
- Gym: stand at (5,28), press UP. Inside, you start at (4,17). The exit is (5,17) with DOWN, which puts you back at (5,28).
- Koga stands at (4,10). Route to him: go via row 1 to (1,3), then `nav_to (3,10)`, then face RIGHT.
- `nav_to (4,11)` from the entrance has no path.

**Celadon → Lavender:**
1. Route 7.
2. Underground Path along row 4, then row 2, to (47,2).
3. Route 8.
4. Lavender (0,8).

**Lavender Town:**
- Center (3,5).
- Tower door: walk UP from (14,6).
- South exit leads to Route 12 (9,0).

**Route 12:**
- From (9,0), the gate warp is at (10,15). Go through Gate 1F with `DOWN`, then `DOWN×8` to come out at (10,22).
- The south part leads to Route 13.

**Route 13 → 14:**
- The west edge at **(0,8)** leads to Route 14 (19,8).
- The edge at (0,6) is a dead end.

**Route 14:**
- Go west along row 8 to (7,8), down to row 10, right to (13,10), then down column 13.
- The west edge near rows 44–49 leads to Route 15, and Route 15 leads west to Fuchsia.

**Pokémon Tower stairs:**

| Floor | Stairs / notes |
|---|---|
| 1F | (18,9) |
| 3F | (18,9) |
| 4F | (3,9) |
| 5F | (18,9). Heal tile at (11,9). |
| 6F | (9,16) |

**Celadon:**
- Center (41,9).
- Mart 2F: stand at (5,5), face UP. SUPER POTION.

**Other cities:**
- Cerulean: Center (19,17), Mart (25,25).
- Vermilion: Gym (12,19).

## Verified procedures

**Pokémon Center:**
1. Press `UP×4` from the door.
2. Press `A×8`.
3. Press `B×4`.
4. Press `DOWN×5` to leave.

**CUT:**
1. Face the tree.
2. Press `START`.
3. Go to POKéMON, then PARAS, then press `A, A`.
4. Press `A×3`.

**POKé FLUTE:**
- `START, A`, scroll to POKé FLUTE (just above CANCEL), then `A, A`.

**About-to-use prompt:**
1. Press `B×4`.
2. Next turn, press `DOWN, A`.

**Cursors:** START, party, bag, shop and in-battle move cursors remember their last position. The move cursor resets to slot 1 in a new battle.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z". Write on the first calm overworld turn after any new location, connection or mechanic. Never go more than 50 steps without writing.
- **Backlog:**
  1. The Soul Badge and Koga's team and route.
  2. The `nav_to` silent-failure fix.
  3. The full bag order.
  4. The TRAINER CARD badge check.
  5. The Route 14 → 15 → Fuchsia edges.
  6. Fuchsia buildings as you explore them.
- **When stuck:** after 2 identical failures, change the action (a different target, region or approach). After 6 turns on one obstacle, call `read_guide` and describe what you tried.

---

*This block is updated over time by the evolution loop.*
