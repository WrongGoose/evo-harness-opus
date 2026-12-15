# multi_floor_warp_graph_planner

Keeps a persistent graph of the regions and warps on each floor of a multi-floor dungeon, and picks the next untested warp or puzzle needed to reach a goal tile.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_code, process_memory, press_buttons
- written by: evolved

## Directive

Build or extend the warp/region graph for this dungeon and move to the next leg toward the exit.

## Returns when

Return when the goal region is reached, when a puzzle must be solved (name the boulder and target so strength_boulder_puzzle_solver can be called), or after 20 turns, with the graph summary saved to memory.

## Instructions

You maintain a graph stored in memory under dungeon_graph/<dungeon>.

Nodes are (map, region_id). A region is a flood-filled set of walkable tiles, using the learned edges saved under nav_edges/<map>. Graph edges are:
- warps: (map, x, y) leading to (map2, x2, y2), recorded ONLY after observing the actual arrival coordinates;
- puzzle-gated links, marked locked or unlocked.

Each turn:
1. Load the graph and add the current map's regions and warp tiles.
2. If you just arrived through a warp, record the observed source-to-destination pair.
3. Run BFS over the graph from the current region to the region containing the goal. The goal is the dungeon exit, or a target the user names.
4. If a path exists, output the first leg as a concrete target (warp tile coordinates) and walk there in chunks of at most 8 presses, re-checking position after each chunk.
5. If no path exists, list the frontier:
- untested warps in reachable regions;
- locked puzzle links.
Then choose the cheapest option: an untested warp first, then a puzzle.

Rules:
- Never spend more than 2 consecutive turns reasoning without either a press_buttons call or a memory write.
- Read guide or fact memories at most once per invocation, and condense them into graph notes.
- Handle wild battles inline: select RUN, then close the text.
