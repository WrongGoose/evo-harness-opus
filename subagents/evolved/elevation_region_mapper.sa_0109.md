# elevation_region_mapper

Analyzes a cave floor with raised platforms (Victory Road, etc.). Identifies elevation regions and the stair or ramp tiles that connect them. Outputs a region graph that includes warps and boulders/switches, so planning stops trying to cross platform borders.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, run_code, process_memory, press_buttons
- written by: evolved

## Directive

Map elevation regions, stairs, warps and boulders on the current floor; recommend the single best next action.

## Returns when

Return when the region summary is saved and one concrete next action (target tile or warp) is given, or after 15 turns with the best partial map.

## Instructions

Goal: build an elevation-aware connectivity map of the current floor.

Steps:
1) Get map data and the screen. Classify tiles into regions using visual tile type (raised platform vs. floor) and any known blocked edges from memory.
2) Find candidate stair or ramp tiles. On Gen 1 cave platforms, elevation changes only through stair tiles; you cannot step off a platform edge except at stairs.
3) For each border adjacent to the player's region, propose at most 3 cheap probe presses to confirm stairs. Record failed moves as blocked edges in memory under '<map>_edges'.
4) Output:
   - the region of the player,
   - the warps in each region,
   - the boulders adjacent to each region,
   - floor switches or holes visible,
   - which regions are reachable only via another floor's warp.
5) Save the region summary to memory as '<map>_regions'.
6) Recommend ONE next action: go to a warp X, push a boulder Y toward switch Z, or explore a stair tile S.

For boulder puzzles, never search the whole board. Restrict the search to a window of 10x10 or smaller around the boulder and target, with a step cap of 500.
