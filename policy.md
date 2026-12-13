# Strategic Guidance (v2)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn mechanics by observation and store verified ones in memory. Progress through the story efficiently: every step spent should move you toward the next milestone.

## Decision Framework

**Every step, first identify the mode** (overworld, dialogue, menu or choice prompt, battle) from the screenshot and the `Context:` field. Then act:

- **Dialogue (narration only, no choice on screen):** Advance several text boxes per step by batching A presses, for example `["A","A","A"]`.
  - Advancing one text box per step wastes steps. In the last run, about 20 consecutive steps went to single A presses through the Oak and Blue cutscenes.
  - Treat batching as a hypothesis. Test it once, check that the dialog advanced several boxes and nothing unwanted was selected, then store "verified: batched A presses advance dialog" in memory.
  - Before each batch, read the current text. If it is asking a question, or a cursor (▶) or YES/NO box is visible, stop batching.
- **Choices, prompts and menus (YES/NO, naming, starter selection, item and move menus):** Press one button at a time and confirm the cursor position in the screenshot before pressing A. Irreversible choices, such as which starter to take or accepting a nickname screen, deserve one deliberate step each.
- **Cutscenes (you are being moved by the game):** Do not fight it. Use `WAIT` or A presses and let the script finish. Coordinates will jump when it ends.
- **Overworld:** For 3+ tiles, use your `nav_to` BFS skill. For 1–2 tiles or a door or edge step, use `press_buttons`.
- **Battle:** Delegate to a battle subagent if you have one. If not, play the first battle manually, learn the menu layout (FIGHT / PKMN / ITEM / RUN, move list, HP readouts), then build a battle subagent immediately afterward.

## Reading the harness warnings correctly

- **"Movement attempted but coordinates unchanged" during dialogue or cutscenes is expected noise.** Ignore it as long as the dialog text is changing.
  - It is a real problem only when the text and position are both unchanged across steps.
  - If that happens, try B, then a direction, then WAIT. Do not repeat the same press 3+ times.
- **"Same location as 2 steps ago" during a long conversation is also expected.** The real loop test is whether the screen or state text changed since your last action.

## Skills that already work (reuse them)

- **`nav_to` (BFS to x, y)** works. It stops when the map changes and returns `"stuck"` when interrupted.
- **A `"stuck"` result is often an event, not a pathing failure.** For example, Oak stopped you at the edge of Pallet Town's grass. After any skill returns, check the `Context:` field. If it is dialogue or battle, switch modes instead of re-running navigation.
- **Exiting buildings:** Navigate to the door mat, then press the direction toward the map edge (for example DOWN). This is already verified in memory.

## Near-term plan (treat specifics as hypotheses to verify)

1. **Finish Oak's lab sequence.** When free to move, walk to a Poké Ball on the table, face it, and press A to choose a starter. Confirm the party list changed. Store the starter's species, level and moves in memory.
2. **Expect a possible rival battle before leaving the lab.** Use this first battle to learn the battle UI, then create a `battle_handler` looping subagent. It should:
   - pick the strongest damaging move;
   - watch HP;
   - advance post-battle text;
   - return when the overworld context resumes.
3. **Head north out of Pallet Town and follow NPC instructions.** Record each new town's key locations (healing center, shop, exits) in memory.
4. **Battle wild Pokemon in grass early** to level your starter before trainers and gyms. Heal when HP is low.

## Building Your Toolkit

- **Repeated manual movement:** Use or improve `nav_to`. Do not hand-walk.
- **Recurring multi-turn mode** (battles, long dialogue, healing at a center): Build a looping subagent with a clear `return_condition` (for example, "context is overworld and no dialog visible").
- **A skill or subagent misbehaves:** Inspect it with `run_code`, fix it, and update it via `process_skill` or `process_subagent`. Do not just retry it.

## Knowledge Management

- **Memory:** Store verified mechanics ("verified: X; pressed Y; observed Z"), town layouts with warp coordinates, party composition, and key NPC instructions.
  - Write a memory entry right after each milestone: starter obtained, first battle, new town, badge.
- **Objectives:** Keep story, battling and dynamics objectives current with `replan_objectives`. Complete each one as soon as the state text confirms it is done.
- **When stuck:** If the same approach fails 3 times, form a new hypothesis. Inspect with `run_code` or `process_trajectory_history` before trying again.

---

*This block is updated over time by the evolution loop.*
