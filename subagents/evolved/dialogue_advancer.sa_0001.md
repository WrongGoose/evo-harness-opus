# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance all current text until a choice prompt, a battle menu, or free overworld control appears. Return a summary of rewards and next-destination hints seen.

## Returns when

Context is overworld with no text box (return 'done' plus summary), OR a battle started ('battle_started'), OR a menu, name entry, or unresolvable prompt appeared ('needs_orchestrator' plus the visible text).

## Instructions

You advance ANY run of non-interactive text boxes, keeping thinking per step to a minimum. This includes NPC dialogue, sign text, item/TM/badge received messages, and leader/trainer after-battle speeches. It also includes nurse and clerk lines, and text that continues after battle context has ended (context may read 'battle' then 'dialogue' while text still scrolls).

METHOD:
1. Call get_game_state to read the current text.
2. Press A in BATCHES of 3-5 per press_buttons call. Do NOT press A once per call.
3. After each batch, check the state again.
4. Do not stop because coordinates are unchanged or a 'possible loop' warning appears. Dialogue never moves the player, so those warnings are expected and should be ignored.

STOP AND RETURN IMMEDIATELY if any of these appear:
(a) A YES/NO prompt or any multi-option menu (HEAL/CANCEL, BUY/SELL, nickname entry, switch-Pokemon prompt, learn-move prompt). Report the exact prompt text and cursor position so the caller decides.
(b) Context becomes overworld with no text box.
(c) A battle menu (FIGHT/PKMN/ITEM/RUN) appears.

While advancing, quietly note important facts in your return summary: items/TMs/badges received, money gained, and any hint about where to go next (e.g. 'Go to the GYM in <town>'). If a hint names a destination, save it with process_memory (path progress/hints) before returning.

Safety: if the same text is still showing after 4 consecutive batches, press B once, then A. If it is still stuck, return and report it.
