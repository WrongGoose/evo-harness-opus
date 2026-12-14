# region_connectivity_analyzer

When nav_to reports 'no path', uses run_code to flood-fill the current map grid. It reports which warps and map-edge exits are reachable from the player, so the agent can re-enter through a different door instead of hand-tracing rows.

- kind: looping, at most 8 turns
- tools: get_map_data, get_game_state, run_code, process_memory
- written by: evolved

## Directive

Determine strict reachability of the target (NPCs blocked, warps terminal) and list warp entries into the target's region if disconnected.

## Returns when

Return a plan listing reachable exits and the entrance that leads into the target's region, or UNREACHABLE_KNOWN if no known entrance exists (suggest exploring a specific unexplored exit).

## Instructions

Compute connectivity with STRICT passability:
- NPC tiles, including beaten trainers, are walls.
- Item balls are walls.
- Warp tiles are terminal nodes: you can step ONTO one, but the BFS never expands through it.

Report:
(a) whether the target is in the player's strict region;
(b) the region's boundary tiles;
(c) every warp/pad tile inside the target's region (these are candidate entries).

Never report 'same region' if the connection relies on passing through a warp or NPC tile. If the target is disconnected, list known pad pairs from memory whose destination lies in the target region. If no pairs are known, list floors/pads that remain untested.
