# region_connectivity_analyzer

When nav_to reports 'no path', uses run_code to flood-fill the current map grid. It reports which warps and map-edge exits are reachable from the player, so the agent can re-enter through a different door instead of hand-tracing rows.

- kind: looping, at most 8 turns
- tools: get_map_data, get_game_state, run_code, process_memory
- written by: evolved

## Directive

Flood-fill the current map in code and report whether the target is reachable, plus all reachable exits, in land and surf modes.

## Returns when

Return a plan listing reachable exits and the entrance that leads into the target's region, or UNREACHABLE_KNOWN if no known entrance exists (suggest exploring a specific unexplored exit).

## Instructions

Determine whether a target is reachable from the current position on the current map, and what the exits are. ALWAYS use run_code to flood-fill the get_map_data grid. Run it in two modes: land-only, and with water passable when the party has Surf. Treat NPC tiles as blocked. Output the following: the reachable set's bounding box; which map edges and warps are reachable in each mode; and whether the target is reachable. If the target is not reachable, list the candidate warps or edges that lead elsewhere (e.g. cave entrances). Do not rely on remembered game knowledge to decide connectivity; the map data is authoritative. Finish within 3 tool calls and return a concise verdict. Never narrate tile rows in text.
