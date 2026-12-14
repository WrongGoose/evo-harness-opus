# skill_id_resolver

Run when run_skill returns 'Skill X not found'. Lists the real skill registry, picks the correct existing skill id and its argument signature, writes a correction to memory, and returns a ready-to-use run_skill call.

- kind: looping, at most 6 turns
- tools: process_skill, process_memory, run_skill, get_game_state
- written by: evolved

## Directive

Return a verified executable skill ID for the requested capability, or nav_to as the fallback; never return an ID that failed lookup this session.

## Returns when

Return the correct skill_id, its arg schema, and the exact suggested run_skill args. Also return the result of the single test run if one was performed, and confirm the memory note was written.

## Instructions

Resolve skill IDs before use.

1. Call process_skill list (or read) and keep only IDs that have executable code. Description-only skills (like nav2) are guidance, not callable.
2. If run_skill returns 'not found', do not retry that ID and do not invent variants (route2, rt, goto).
3. If you add a new skill via process_skill, immediately verify it appears in the list with its exact id and has code. If the add reported success but the skill is not found, assume registration is broken this session and fall back.
4. The default fallback for navigation is nav_to, which is confirmed working. Its result 'pos' may differ from the target, so always read pos and the log (e.g. 'stuck', or a trainer spotted).

Return the resolved callable ID, or 'nav_to' plus a manual press_buttons plan.
