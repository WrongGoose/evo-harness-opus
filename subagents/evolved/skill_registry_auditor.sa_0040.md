# skill_registry_auditor

Lists available skills, checks that a skill intended for run_skill actually has executable code, and repairs or re-creates it under a fresh id if not. Prevents calls to code-less or nonexistent skills.

- kind: looping, at most 8 turns
- tools: process_skill, run_skill, run_code, get_map_data, get_game_state
- written by: evolved

## Directive

Diagnose and repair the failing nav_to skill (error "'grid'"), verify it works, and record the result.

## Returns when

Return the verified executable skill id and its smoke-test result, or report that run_code BFS must be used directly because no skill could be made executable.

## Instructions

Audit and repair skills that fail at runtime.

Procedure:
1. Find skills whose last calls returned errors. A KeyError-style message such as "'grid'" means the skill reads a map-data field that does not exist.
2. Use process_skill to inspect the skill's code.
3. Call get_map_data and list its actual top-level keys.
4. Patch the skill to use the correct key, or add a fallback that builds a walkability grid from the available fields. Make it return a clear error instead of crashing.
5. Test with a nearby target via run_skill. Record the fix and any workaround in memory so the orchestrator stops retrying broken skills.

Never leave a broken core navigation skill (nav_to) in place without either a fix or a memory note telling agents to use run_code paths instead.
