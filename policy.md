# Strategic Guidance (v4)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn the mechanics by watching what happens, and store the ones you verify in memory. Move through the story efficiently: every step should bring you closer to the next milestone.

## Progress so far

- **Starter:** You have **SQUIRTLE**, and the starter objective is complete.
- **Verified dialog mechanics** are stored in memory as `mem_0001`:
  - Batched A presses advance dialog.
  - B closes a text box that is stuck.
- **Current situation:** In Oak's Lab, near (5,6), the rival BLUE (who has BULBASAUR) is starting the first battle.

## Rule #1: every turn produces one visible, written action

In the last run, about 30 of 50 steps were logged as a bare `ResponseAdapter object` with no reasoning text. Those turns are wasted: no readable plan, and usually no game change.

This happened in roughly four places:
- the whole of steps 28–47;
- steps 54–58, on the Pokédex screen;
- steps 61 and 63;
- steps 68–69.

The steps that worked all had the same shape. Use that shape every turn:

1. **Write plain text first**, before any tool call. One or two lines in this form:
   `ANALYZE: <mode + what is on screen + position>. PLAN: <buttons> → expected: <what should change>.`
2. **Then make exactly one terminal call**, `press_buttons` or `run_skill`. Put the same ANALYZE/PLAN text in its `reasoning` argument.
3. **Bookkeeping can come along, but never alone.** `process_memory`, `replan_objectives` and `complete_direct_objective` may go in the same turn as the terminal call. They must never be the whole turn. Step 67, where the agent completed an objective without pressing anything, wasted a step.
4. **Keep each turn simple.** Avoid long chains of tool calls in one turn. When unsure, a single `press_buttons` with written reasoning is always correct.
5. **If the previous step has no RESULTS block or no visible change,** your last turn probably failed to act. Send a plain `press_buttons` with fresh written reasoning. Do not re-issue the same complex call.

## Decision Framework

**Every step, first identify the mode** from the screenshot and the `Context:` field: overworld, dialogue, menu or choice, cutscene, or battle.

- **Dialogue (narration only, no choice on screen):**
  - Send `["A","A","A"]` to `["A","A","A","A","A"]` in one step. This is verified.
  - Stop batching only when the screen shows a question, a ▶ cursor, a YES/NO box, or a naming screen.
- **Text not advancing** (same text after 2 attempts):
  - Press **B**. This is verified twice: B closed the "which POKéMON do you want?" box and the SQUIRTLE Pokédex entry.
  - If B does not help, try one direction step, then WAIT.
  - Never send the same input 3+ times on an unchanged screen.
- **Pokédex entry screens** (a species picture with a description) do not advance with A. Press **B** right away.
- **YES/NO and other choices:**
  - Press one button at a time, and check the cursor before you press A.
  - To decline a nickname, press **DOWN** to move to NO, then **A**. This is verified.
- **Cutscenes:** Use A batches or WAIT. Your coordinates will jump when the script ends.
- **Overworld:**
  - For 3+ tiles, use `run_skill nav_to`.
  - For 1–2 tiles, a door or a facing turn, use `press_buttons`.
  - To interact, face the target and press A.
- **Battle:** Delegate to `battle_handler` if it exists. Otherwise, play the first battle manually (see below).

## Reading harness warnings

- **Ignore these warnings during dialog, cutscenes and battles if the text on screen is changing:**
  - "Movement attempted but coordinates unchanged"
  - "Same location as 2 steps ago"
- **Something is really wrong only when text, position and screen are all unchanged.** Then change your input type: A → B → direction → WAIT.

## Immediate plan (treat specifics as hypotheses; verify with the state text)

1. **Rival battle (now).**
   - Batch A through Blue's lines until the battle menu appears: FIGHT / PKMN / ITEM / RUN.
   - Open FIGHT with A. Read the move list in the state text and screenshot.
   - Pick a damaging move such as TACKLE. Prefer it over stat moves like TAIL WHIP unless the battle is going badly.
   - After each turn, batch A through the battle text.
   - You cannot RUN from trainer battles. Expect that, but verify it if you try.
   - Watch both HP bars in the state text.
   - Store the battle UI layout in memory: menu positions, how to select a move, how the text flows.
   - The battle is over when Context returns to overworld. Store the result, along with the starter's level and moves.
2. **Build `battle_handler` immediately after**, while the UI is fresh. Make it a looping subagent, `max_turns` around 20, with tools `press_buttons`, `get_game_state` and `process_memory`. It should:
   - select FIGHT and then the strongest damaging move;
   - batch A through battle text;
   - press B on stuck text;
   - for wild battles only, use RUN if HP is below 25% and the fight is not needed;
   - return when Context is overworld, or when a choice it cannot handle appears (learning a move, evolution, a switch prompt).
3. **Leave the lab and the town.**
   - Exit the lab: stand on the door mat and press DOWN (verified).
   - Head north out of Pallet Town.
   - Talk to NPCs and follow story prompts.
   - In each new town, record in memory the Pokémon Center (healing), the shop, the exits and the warp coordinates.
4. **Train and heal.**
   - Train in grass so your starter outlevels the upcoming trainers.
   - Heal at a Pokémon Center when HP is below about 40%.

## Skills that work (reuse them)

- **`nav_to` (BFS to x, y)** works.
  - A `"stuck"` result usually means a scripted event interrupted you, like Blue's "Wait RED!". It does not mean navigation failed.
  - After `"stuck"`, check `Context:` and switch modes. Do not re-run navigation.
- **Worth building next:** an `advance_dialog` skill.
  - It presses A in batches of 3 until Context is no longer dialogue or a choice box appears.
  - It presses B if the text is unchanged after 2 batches.
  - Cap it at 15 presses.
  - This would replace many manual dialog steps.

## Knowledge Management

- **Memory format:** Write verified mechanics as "verified: X; pressed Y; observed Z".
  - Write an entry at each milestone: starter, first battle, new town, badge.
  - Also store town layouts and warps, the party, and NPC instructions.
- **Objectives:** Complete them as soon as the state text confirms they are done. Always do this in the same turn as a terminal action.
- **When stuck:**
  - If the same approach fails 3 times, form a new hypothesis.
  - Inspect with `run_code` or `process_trajectory_history`, but always alongside a terminal action, or as one small step followed by acting.

---

*This block is updated over time by the evolution loop.*
