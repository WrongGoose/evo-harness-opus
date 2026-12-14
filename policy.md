# Strategic Guidance (v59)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (verified on the TRAINER CARD at step 5171):** 5 badges. They are Boulder, Cascade, Thunder, Rainbow and Soul. Volcano, Marsh and Earth are still missing.
- **Story done:**
  - Giovanni at the Rocket Hideout.
  - Pokémon Tower.
  - POKé FLUTE received.
  - Route 12 Snorlax cleared.
  - Routes 13 to 15 crossed.
  - Koga beaten.
  - Safari Zone done.
  - **HM03 SURF** received from the Safari Secret House guru.
  - **HM04 STRENGTH** received from the Warden for the GOLD TEETH (step ~5161).
- **Team:**
  - BLASTOISE, about Lv44, **max HP 144**.
  - Teaching HM03 gave the message "BLASTOISE knows SURF". **Its current move list is unverified.** Check it on the first calm turn (see FIRST THINGS 2).
  - Paras knows CUT.
- **Key items (verified):** S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs, HELIX FOSSIL, TOWN MAP.
- **Bag order (verified):** The list goes … SILPH SCOPE … POKé FLUTE, then **HM03, HM04** near the end, then CANCEL.
  - Fast way to reach the HMs: open ITEM, press `DOWN×15` in **one** call. The cursor stops at CANCEL.
  - Then press `UP×2` for HM03, or `UP×1` for HM04.

---

## Lessons from steps 5151–5200

1. **What worked. Keep doing these.**
   - Trading the Warden for HM04.
   - Checking badges on the TRAINER CARD.
   - Writing one combined memory entry.
   - Walking **manually down through ledges** on Route 19 after `nav_to` failed there.
2. **The Warden dialog cost 16 turns** (steps 5153–5168) because you pressed only A×1 to A×4 per call. The fix is in the NPC dialog row of the Text batching table below.
3. **Five malformed or empty calls** happened at steps 5176, 5179, 5180, 5189 and 5191. Each one came from long reasoning: bag-order theorising and route planning written as paragraphs. **Over 30 words of reasoning almost always produces a broken call.** Decide the route in one line and act.
4. **`nav_to` cannot cross ledges** (`↓ ← →` tiles). It reported "no path from (8,0)" on Route 19. In Fuchsia it returned `log []` and dropped you in the pocket at (7,32).
   - When ledges lie between you and the target, use `press_buttons` with up to 8 directions to hop the ledges.
   - Then go back to `nav_to`.
5. **Earlier lessons still apply:**
   - The `nav_to` error `"'grid'"` means a wild battle interrupted the walk. Run away, then retry the same target.
   - Safari RUN is `DOWN, RIGHT, A`.

---

## FIRST THINGS TO DO NOW

1. **Finish the Route 19 trainer battle.** Use SURF if the state text shows it in the move list; otherwise use BUBBLEBEAM.
   - Swimmers usually have water types. Against them, BITE or SKULL BASH are fine.
   - Heal if HP is below 70.
2. **Verify SURF.** Read BLASTOISE's moves in the state text or party data.
   - If SURF is missing, open the bag (`DOWN×15`, then `UP×2`) and use HM03 on BLASTOISE.
   - When it asks which move to forget, forget **SKULL BASH**.
   - Store the result: "verified: BLASTOISE moves = …".
3. **Surf south from Route 19.**
   - Stand on a shore tile facing the water `W`.
   - Press `START`, open POKéMON, choose BLASTOISE, then choose SURF from the field menu. Press `A` on each choice.
   - Expect the player sprite to change and your position to move onto water.
   - If there is no SURF option in the field menu, BLASTOISE does not know SURF. Go back to step 2.
   - Store: "verified: surf procedure".
4. **Head for Cinnabar Island.** This is a hypothesis: Route 19 goes south, then west along Route 20 to Cinnabar.
   - Swimmer trainers are on the way. Heal between fights.
   - If a part of the sea is blocked, test the other approach: Pallet Town south, then Route 21, then Cinnabar.
5. **At Cinnabar:**
   - Pokémon Center first.
   - The Gym is probably locked. Hypothesis: the **SECRET KEY is in the Pokémon Mansion** (the burned building).
   - Explore the Mansion floors, pick up items, and watch the bag for SECRET KEY.
   - Blaine uses fire types, so BLASTOISE's water moves are ideal. Use SURF, or BUBBLEBEAM until SURF is confirmed.
6. **Alternative or later route: Saffron City.**
   - Hypothesis: the gate guards want a drink. A drink may come from the Celadon Mart rooftop vending machine.
   - Silph Co. is then likely to need a CARD KEY, and Sabrina is a psychic type.
7. **STRENGTH:** not needed yet. It probably moves boulders, which matters later in Seafoam and Victory Road.
   - Teach it later to a spare Pokémon, not to BLASTOISE.

---

## Navigation

- **Primary tool: `run_skill nav_to {"x":X,"y":Y}`.** **`nav` and `nav2` DO NOT EXIST.**

| Result | Meaning / next action |
|---|---|
| `log ["arrived"]` | Done. On an edge or door tile, press that direction 1–2 times. |
| `error "'grid'"` | A wild battle started. Run, then **retry the same target**. |
| `"no path"` with ledges between you and the target | Hop the ledges with `press_buttons` (≤8 directions), then use `nav_to`. |
| `"no path"`, `log []`, or bouncing between two tiles | **No-path protocol** (below). Never repeat the same target. |
| `"stuck"` with dialog | A trainer spotted you. Battle, then re-run. |
| `"stuck"` with no dialog | Pick a different row or column 3–6 tiles away. |
| Location changed | Store the connection in memory. |

**No-path protocol.** Decide in one line, with no tracing, then act:
1. Check for ledges or water first. Use manual presses for ledges and SURF for water.
2. Go back out the warp or edge you came in by. Then re-enter through a **different** door or edge.
3. Or try one intermediate tile in the opposite corner of the map.
4. After 2 failures, `read_guide` is acceptable if it is open.

**On water,** `nav_to` may not path across `W` tiles. Use `press_buttons` with up to 8 directions per call, and check your coordinates after each call.

**Talking to an NPC:** stand on the adjacent tile, face the NPC, press `A`. Then follow the Text batching rules.

Ignore the "same location" and "coordinates unchanged" warnings during battles, dialog and menus.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons or args> → expect <change>.` Then make exactly **one** well-formed call, with a non-empty `buttons` array or `args`.
2. **Banned:**
   - Reasoning over 30 words.
   - Map tracing.
   - Theorising about bag order or routes in prose.
   - An empty or malformed call, or parallel calls.
   - Text after the call.
   - Calling a skill id that returned "not found".
3. **Defaults when unsure:**
   - Battle, dialog or transition screen: `["A","A","A"]`.
   - Overworld: `nav_to`.
   - Menu: `["B"]`.
4. **When the same failure happens twice, change the action.**
5. **Trust the state text** (HP, PP, items, moves, coordinates).
6. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Text batching (one turn each)

| Screen shows | Press |
|---|---|
| **NPC monologue, no YES/NO** | `A×8` per call. Fewer presses waste turns, as at the Warden. |
| NPC text after "received X" | `B×6`. B advances the text but does not re-talk. Then move one tile away. |
| A YES/NO prompt | Read it, then press `A` for YES. Use `B` only for NO. |
| Trainer or leader speech | `A×6` |
| "X wants to fight" / "Go! BLASTOISE!" | `A, A, A` |
| FIGHT menu, cursor on the wanted move | `A, A` |
| Enemy-move or status text, then attack again with the remembered move | `A, A, A` |
| Trainer "Foe fainted" / EXP text | `A×3` |
| **"Trainer is about to use X!"** | `B×4`, then next turn `DOWN, A` |
| Wild "fainted" | `A×6` |
| Victory / prize text | `A×10` |
| Level-up box | `A×3` |

**Move-learn prompt:**
- Never forget SURF, BUBBLEBEAM or BITE.
- SKULL BASH is the move to forget.

---

## Battle rules (at most 10 buttons per call)

**Wild battles: run.** Press `A`, then `DOWN, RIGHT, A`, then `A`. This works in the Safari Zone too.

**Trainer battles.** In a fresh battle the cursor is on slot 1. Within a battle it remembers the last move used. **Count slots from the move list in the state text.**

| Foe | Move |
|---|---|
| Weak normal foes and water foes | BITE |
| Psychic foes | SURF or WATER GUN |
| Fire, Rock, Ground, Poison foes and gym leaders | **SURF** (strongest). Use BUBBLEBEAM if SURF is absent. |

**Status cures:**
- SLP → AWAKENING.
- PAR → PARLYZ HEAL.
- PSN → ANTIDOTE, or a Pokémon Center.

**Item use:**
- In battle: `DOWN, A` (ITEM), then the counted DOWNs, then `A, A, A`.
- Out of battle: `START`, ITEM, the counted DOWNs, `A×4`, then `B×3`.

**HP thresholds (max 144):**

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer, mid-battle | 70 |
| Out of battle or before a sea crossing | 90 |
| Gym leader | Start above 125 |

---

## Verified locations and routes

**Fuchsia City:**
- Center: stand at (19,28), press UP.
- Gym: stand at (5,28), press UP.
- Warden's House: stand at (27,28), press UP. The Warden is at (2,3); stand at (2,4) facing UP. He is done.
- **South exit:** `nav_to (18,30)`, then `DOWN×6` hops the ledge onto Route 19 at (8,0).
- The pocket at (7,32) is a dead end.

**Route 19:**
- From (8,0), go `DOWN×4`, then `LEFT×2, DOWN×2` to (6,6), then down toward the water at row 10.
- There is a trainer near (6,7).

**Safari Zone** (the door decides which pocket you land in):
- East (2,5) + LEFT → North.
- North (3,34) + DOWN → West main area.
- North (8,34) + DOWN → an isolated dead-end column.

**Celadon → Lavender:** Route 7 → Underground Path → Route 8 → Lavender (0,8).

**Lavender Town:**
- Center (3,5).
- South exit leads to Route 12 (9,0).

**Routes 12 to 15 lead to Fuchsia:**
- Route 13: the west edge at (0,8) leads to Route 14 (19,8).
- Route 14: the west edge at rows 44–49 leads to Route 15.

**Other cities:**
- Celadon: Center (41,9). Mart 2F: stand at (5,5) for SUPER POTION. The rooftop vending machine is a hypothesis for the drink.
- Cerulean: Center (19,17).
- Vermilion: Gym (12,19).

## Verified procedures

- **Pokémon Center:** `UP×4`, `A×8`, `B×4`, `DOWN×5`.
- **CUT:** face the tree, `START` → POKéMON → PARAS → `A, A`, then `A×3`.
- **POKé FLUTE:** `START`, ITEM, scroll to POKé FLUTE, `A, A`.
- **Teach an HM:**
  1. Select the HM in the bag, then `A`, `A` (USE).
  2. Press `A×2` through "Booted up / contained", then `A` for YES.
  3. Pick the Pokémon and press `A`.
  4. If it asks which move to forget, choose SKULL BASH.
- **TRAINER CARD:** `START`, then the RED entry, `A`. Close it with `B×3`.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
  - Write on the first calm turn after any new item, location or mechanic.
  - Never go more than 50 steps without writing.
  - **Writing memory is its own whole turn**: one `process_memory` call and nothing else.
- **Backlog:**
  1. The BLASTOISE move list.
  2. The surf procedure.
  3. The Route 19 ledge path and the Fuchsia south exit.
  4. `nav_to` cannot cross ledges.
  5. The `B×6` after "received" rule.
  6. Bag order with the HMs at the end.
- **When stuck:** after 2 identical failures, change the action. After 6 turns on one obstacle, `read_guide`.

---

*This block is updated over time by the evolution loop.*
