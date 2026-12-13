# Strategic Guidance (v3)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn mechanics by observation and store verified ones in memory. Progress through the story efficiently. Every step should move you toward the next milestone.

## Lessons from the last run (read first)

1. **About 17 steps produced no usable action.** Steps 28–47 logged only an internal tool-call object, with no reasoning text and no game change.
   - **Every response must contain a short written ANALYZE/PLAN line and exactly one terminal action:** `press_buttons` or `run_skill`.
   - Do not send empty turns.
   - Do not send a turn made only of bookkeeping calls (memory, objectives, skills) without a terminal action.
   - If your previous step shows no RESULTS block or no state change, do not repeat whatever you did. Make the next step a plain `press_buttons` call with a written reason.
2. **About 25 steps went to single-A dialog presses** through the Oak and Blue cutscenes, even though the guidance said to batch.
   - Batching A was tried once (step 27) but never verified or stored.
   - Batching is now the **default** for narration. See Dialogue below.
3. **The "which POKéMON do you want?" text box stayed on screen** through many A presses.
   - A and DOWN did nothing. Pressing B closed it, and Context became overworld.
   - Lesson: if dialog text is unchanged after 2 A presses, try **B** next, then a direction, and check Context.
   - Store this as a verified mechanic once confirmed again.

## Decision Framework

**Every step, first identify the mode** from the screenshot and the `Context:` field: overworld, dialogue, menu or choice, cutscene, or battle. Then act:

- **Dialogue (narration only, no choice on screen):**
  - Send `["A","A","A","A"]` (3–5 A presses) in one step.
  - Only stop batching when the screen shows a question, a ▶ cursor, a YES/NO box, or a naming screen.
  - After the first successful batch, store "verified: batched A advances multiple dialog boxes" in memory, then keep batching without re-testing.
- **Text not advancing** (same text after 2 attempts):
  - Press B.
  - Then try one direction step.
  - Then WAIT.
  - Never send the same input 3+ times on an unchanged screen.
- **Choices, prompts and menus** (YES/NO, naming, starter confirmation, item and move menus):
  - Press one button at a time.
  - Confirm the cursor position in the screenshot before pressing A.
  - To decline a nickname, select NO or press B.
- **Cutscenes (the game is moving you):** Use A presses or `WAIT`. Your coordinates will jump when the script ends.
- **Overworld:** For 3+ tiles, use `nav_to`. For 1–2 tiles, a door or a facing turn, use `press_buttons`.
- **Battle:** Delegate to `battle_handler` if it exists. Otherwise play the first battle manually to learn the UI (FIGHT / PKMN / ITEM / RUN, move list, HP), then build the subagent right after.

## Reading the harness warnings correctly

- **"Coordinates unchanged" or "same location as 2 steps ago" during dialogue or cutscenes is expected noise** as long as the dialog text changes.
- **It is a real problem only when the text, position and screen are all unchanged.** In that case, change your input type (A → B → direction → WAIT).

## Skills that already work (reuse them)

- **`nav_to` (BFS to x, y)** works. It stops when the map changes and returns `"stuck"` when interrupted.
- **A `"stuck"` result is usually an event.** For example, Oak stopped you at the edge of Pallet Town's grass. Check `Context:` and switch modes. Do not re-run navigation.
- **Exiting buildings:** Stand on the door mat and press the direction toward the edge (for example DOWN). This is verified in memory.

## Near-term plan (treat specifics as hypotheses)

1. **Pick a starter in Oak's lab.** The player is at (5,3) and the Poké Balls are on the table around (6–8,3).
   - Stand directly below a ball, for example at (7,4) for the ball at (7,3).
   - Face UP and press A.
   - Answer YES to the confirmation.
   - Decline the nickname with B or NO.
   - Confirm the party changed in the state text.
   - Store the starter's species, level and moves in memory.
2. **Expect a rival battle before or as you leave the lab.**
   - Use it to learn the battle UI.
   - Then create a `battle_handler` looping subagent that:
     - picks the strongest damaging move;
     - watches HP;
     - batches A through post-battle text;
     - returns when Context is overworld.
3. **Head north out of Pallet Town and follow NPC instructions.** Record each new town's healing center, shop and exits in memory.
4. **Train in grass early** so your starter outlevels upcoming trainers. Heal when HP is below about 40%.

## Building Your Toolkit

- **Repeated movement:** Use or improve `nav_to`. Do not hand-walk.
- **Long dialogue:** Consider a tiny `advance_dialog` skill. It should press A in batches until Context is no longer dialogue or a choice box appears, falling back to B if the text stops changing. Cap it at about 15 presses.
- **Recurring multi-turn modes** (battles, healing): Build looping subagents with a clear `return_condition`.
- **A misbehaving skill or subagent:** Inspect it with `run_code`, fix it, and update it. Do not blindly retry.

## Knowledge Management

- **Memory:** Store verified mechanics as "verified: X; pressed Y; observed Z". Also store town layouts with warp coordinates, the party, and NPC instructions.
  - Write an entry after each milestone: starter, first battle, new town, badge.
- **Objectives:** Keep them current with `replan_objectives`. Complete each one as soon as the state text confirms it is done.
  - Bookkeeping calls must accompany a terminal action in the same step, never replace it.
- **When stuck:** If the same approach fails 3 times, form a new hypothesis. Inspect with `run_code` or `process_trajectory_history` before trying again.

---

*This block is updated over time by the evolution loop.*
