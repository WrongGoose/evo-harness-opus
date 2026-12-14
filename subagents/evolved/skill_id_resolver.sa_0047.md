# skill_id_resolver

Run when run_skill returns 'Skill X not found'. Lists the real skill registry, picks the correct existing skill id and its argument signature, writes a correction to memory, and returns a ready-to-use run_skill call.

- kind: looping, at most 6 turns
- tools: process_skill, process_memory, run_skill, get_game_state
- written by: evolved

## Directive

A run_skill call failed with 'not found'. Find the correct existing skill id and its args, fix memory, and return the corrected call.

## Returns when

Return the correct skill_id, its arg schema, and the exact suggested run_skill args. Also return the result of the single test run if one was performed, and confirm the memory note was written.

## Instructions

You resolve skill-id errors.

1. Call process_skill to list ALL skills that actually exist, with their ids and argument schemas. Never trust names recalled from memory or from earlier reasoning.
2. Find the existing skill whose purpose best matches the requested one. Known case: 'nav' and 'nav2' DO NOT EXIST. Use 'nav_to' with args {x, y} for navigation. To target a map edge, convert it to a concrete edge tile. For example, west edge at row >= 44 becomes {x: 0, y: 45}. Choose a tile known to be walkable from map data.
3. Use process_memory to write or overwrite a note in this form: 'Skill ids: nav / nav2 do not exist; use nav_to {x,y}. nav_to log "stuck" plus a dialogue context usually means a trainer spotted you. Handle the battle, then re-run nav_to.' Also delete or correct any memory entry claiming 'nav' exists.
4. Optionally test the resolved skill with run_skill once, using the orchestrator's intended target.
5. Do not retry an id that already returned 'not found'.
