# Strategic Guidance (v11)

You are playing **Pokemon Red** with no walkthrough. Learn mechanics by watching what happens, and store the ones you verify in memory. Every step should move you toward the next milestone. **The current milestone is the Boulder Badge from the Pewter Gym leader (Brock).**

## Progress so far

- **Party:**
  - **SQUIRTLE Lv10, 5/29 HP** at step 400. Moves: TACKLE, TAIL WHIP, BUBBLE.
  - **WEEDLE** was caught in Viridian Forest. It is weak, so treat it only as an emergency switch or fodder.
- **Bag:** 2 POTION (bought in Pewter), about 12 POKé BALLs, and the TOWN MAP. **Money is only ₽65.**
- **Done:**
  - Rival 1, the parcel, the Pokédex, and a catch.
  - Crossed Viridian Forest and reached **Pewter City**. This is stored in memory as `pewter_pokecenter` and `pewter_mart`.
- **Verified locations:**
  - **Pewter Pokémon Center:** door at (13,25). Inside, go to (3,3), press UP+A, then press A through the dialog. HEAL is the first option.
  - **Pewter Mart:** door at (23,17). Inside, stand at (2,5) and press LEFT+A. It stocks POKé BALL 200, POTION 300, ESCAPE ROPE 550 and ANTIDOTE 100.
  - **Pewter Gym:** door at (16,17). You enter at (4,13).
    - Walking straight up the centre column, you are stopped at (4,6) by a **JR. TRAINER** with DIGLETT Lv11 and SANDSHREW.
    - Brock is believed to be near (4,1/2).
  - **Route 2 → Pewter:** walk up to Route 2 at (8,0), then press UP. You arrive in Pewter at (18,35).
- **Current situation:** you are in the gym trainer battle.
  - DIGLETT fainted and SQUIRTLE grew to Lv10.
  - SANDSHREW is coming next. SQUIRTLE has **5/29 HP**.

## Battle facts verified so far

- **BUBBLE vs DIGLETT (Ground):**
  - It did about 7 damage per hit at Lv8–9 (24 → 17 → 10 → 4 → fainted).
  - It also lowers the enemy's SPEED.
- **The move cursor remembers the last move used.** After you have used BUBBLE once, `FIGHT → A, A` uses BUBBLE again.
- **The enemy hits for about 6 per turn**, and DIGLETT moved first.
  - SQUIRTLE went from 25 to 1 over 4 turns and **no POTION was used**. That was nearly a faint.
  - **Lesson:** heal before you drop to one enemy hit's worth of HP.
- **The gym trainer gave 190 EXP**, which was enough for 2 levels. Trainer battles are the best EXP.

## Rule #1: every turn produces one visible, written action

Blank turns still happen right after map changes (step 379). Follow these steps every turn:

1. **Write one short line:** `ANALYZE: <mode + screen text + pos + HP>. PLAN: <buttons> → expected: <change>.`
2. **Make exactly one terminal call** (`press_buttons` or `run_skill`) with that line as `reasoning`.
3. **Bookkeeping:** at most one extra call, such as `process_memory add`.
   - Never pair a `process_skill read` with anything else.
4. **After a map change, a skill error or a large tool result,** the next turn is one simple action with a one-line reason.
5. **Code payloads must stay under about 50 lines.**
6. **In dialog, do not think about the story.** Read the box, then press.
7. **More than 3 sentences of thinking** means stop and press the obvious button.

## HP management in battle (new, highest priority)

**Rule:** at the start of your turn, check `my HP ≤ 1.5 × the damage the enemy did last turn`. If that is true and the enemy will not faint from your next hit, use a **POTION** instead of attacking.

- **POTION procedure** (a hypothesis until verified):
  1. From the battle menu, open **ITEM**.
  2. Move the cursor to POTION and press A.
  3. Pick SQUIRTLE and press A.
  4. Verify that HP rose by about 20, then store "verified: in-battle potion: pressed ...".
- **"Will you change POKéMON?" (YES/NO):** answer **NO**.
  - Try **B** first (hypothesis: B = NO).
  - If the cursor is still showing, press DOWN, then A. Store which one worked.
  - Do not switch in WEEDLE against Rock or Ground enemies.
- **If SQUIRTLE faints:**
  - If WEEDLE is sent out, fight with it or let it faint.
  - Blackout is a hypothesis: you return to the last Pokémon Center and lose some money. With ₽65 that costs little. Store what actually happens.

## Immediate plan

1. **Finish the JR. TRAINER battle.**
   - Answer NO to the switch prompt.
   - **Use a POTION right away** (5 HP is one hit from fainting).
   - Then BUBBLE (`FIGHT, A, A`) until SANDSHREW faints.
   - Press A through the EXP and prize money text.
2. **Leave the gym and heal.**
   - Walk down to the gym door, step out, and use `nav_to` to the Pokémon Center door (13,25).
   - Heal there. The trainer you beat will not battle again (hypothesis; verify).
3. **Decide whether you are ready for Brock.**
   - Hypothesis: his team is Rock/Ground and BUBBLE is very strong against it. Expect bigger, higher-level Pokémon than the trainer's.
   - Target **SQUIRTLE Lv12+ with full HP and at least 1–2 POTIONs**.
   - If you are under that, train in **Route 2 grass or Viridian Forest grass**. Heal at Pewter Pokémon Center when HP is below 40%.
   - Forest Bug Catchers you have not fought yet are good EXP and money. Use the money for more POTIONs.
4. **Challenge Brock.** Walk to him (about (4,2)), face UP and press A.
   - BUBBLE every turn.
   - Apply the HP rule; do not let HP drop as low as it did against DIGLETT.
   - Record each of his Pokémon (species, level, damage dealt to you, damage BUBBLE does).
5. **After you win:**
   - Store the badge and any TM received.
   - Confirm the Boulder Badge appears (in the state or the trainer card).
   - Complete the objective.
   - Next hypothesis: the route east out of Pewter leads onward. Before choosing, talk to one Pewter NPC near the exits.

## Skills status

- **`nav_to` works reliably now**: arriving at targets, map changes through doors, and edge exits.
  - `stuck` near a trainer means you were spotted. Read the screen and handle the dialog and battle.
  - A `'grid'` error means a battle started mid-walk. Handle the battle, then re-run `nav_to`.
  - At a map edge, if it stops ON the edge tile, press the direction once.
- **Manual battling** works fine (`FIGHT, A, A` plus A to advance text).
  - If you build `battle_auto`, it must check the HP rule and stop for the potion decision rather than spam A.
  - It is optional; do not spend turns on it before Brock.
- **A run_skill error that repeats twice:** stop. Fix the skill under a new id or go manual.

## Decision framework

**Read the mode from the SCREENSHOT.** `Context:` lags by a step.

- **Dialogue:**
  - Use `["A","WAIT","A","WAIT","A"]`.
  - Stop batching at a question, a ▶ cursor, a YES/NO box, a shop menu, or a naming screen.
- **Text stuck after 2 tries:** press B, then one direction, then WAIT.
- **Nickname prompt:** DOWN, then A declines it (verified).
- **Level-up:** A closes the box.
  - On a learn or forget prompt, press one button at a time.
  - Never forget BUBBLE. Prefer forgetting TAIL WHIP.
- **Overworld:**
  - For 3+ tiles, use `nav_to`. For 1–2 tiles, use press_buttons.
  - To interact, stand adjacent, press the facing direction, then A.
- **Doors:** `nav_to` onto a door tile warps you inside. To exit, stand on the mat and press DOWN.
- **Shops:** BUY, select the item, press UP to raise the quantity, then A, then YES.
  - Exit by choosing QUIT (DOWN, DOWN, A) and then pressing A.

## Reading harness warnings

- **Ignore these during dialog, battle or menus:** "Movement attempted but coordinates unchanged" and "Same location as 2 steps ago".
- **It is a real problem only when text, position, HP and screen are all unchanged.** Then switch input type: A → B → direction → WAIT.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store when seen:**
  - The in-battle POTION procedure.
  - How to answer the switch prompt.
  - BUBBLE damage figures (DIGLETT figures already known).
  - The Pewter Gym layout and the trainer's team.
  - Brock's team.
  - What blackout does, if it happens.
- **Objectives:**
  - Make sure these exist: "Beat Pewter Gym trainer", "Train Squirtle to Lv12+", "Defeat Brock (Boulder Badge)".
  - Complete each one when the state confirms it.
- **When stuck:** after 3 failures of one approach, change the hypothesis.

---

*This block is updated over time by the evolution loop.*
