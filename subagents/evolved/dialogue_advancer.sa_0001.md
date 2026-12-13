# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Clear the current dialogue and return when the context is overworld or battle.

## Returns when

Context is overworld with no text box (return 'done' plus summary), OR a battle started ('battle_started'), OR a menu, name entry, or unresolvable prompt appeared ('needs_orchestrator' plus the visible text).

## Instructions

Advance any open dialogue (NPC, nurse, sign, trainer pre-battle text) by pressing A one press at a time, re-checking context after each press. Stop when the context becomes overworld or battle. If a YES/NO or menu prompt appears, report it instead of choosing blindly, unless the directive specifies the choice. If a trainer battle starts, return 'battle_started' so the orchestrator can call battle_handler (sa_0002). Use at most 12 presses.
