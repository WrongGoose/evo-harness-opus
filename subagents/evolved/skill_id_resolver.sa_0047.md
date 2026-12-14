# skill_id_resolver

Run when run_skill returns 'Skill X not found'. Lists the real skill registry, picks the correct existing skill id and its argument signature, writes a correction to memory, and returns a ready-to-use run_skill call.

- kind: looping, at most 6 turns
- tools: process_skill, process_memory, run_skill, get_game_state
- written by: evolved

## Directive

Resolve the real id of a just-added or updated skill, or fall back to run_code with the same logic; never retry a 'not found' id more than once.

## Returns when

Return the correct skill_id, its arg schema, and the exact suggested run_skill args. Also return the result of the single test run if one was performed, and confirm the memory note was written.

## Instructions

Trigger this when run_skill returns 'Skill X not found', especially right after process_skill 'add' reported success.

1. Immediately list or search the skill registry with process_skill.
2. Find the entry by name or description and get its ACTUAL id; the system may assign ids different from the requested id.
3. Retry run_skill with that id once.
4. If the skill truly is absent, do not loop adding it again. Instead, run the same logic directly via run_code and execute the resulting path with press_buttons.

Also handle the case where an updated skill appears to run stale code (old output format): verify the update by reading the entry back. If the code is still old, create the skill under a new name and resolve its real id.
