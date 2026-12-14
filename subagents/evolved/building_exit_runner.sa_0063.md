# building_exit_runner

Gets the player from any floor of a multi-floor building (Silph Co, Rocket Hideout, Pokemon Mansion, Department Store) out to the outdoor map. It uses elevators, stairs, warp pads and card-key gates, preferring verified warp pairs stored in memory.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, run_code
- written by: evolved

## Directive

Exit the current building to the outdoor map as efficiently as possible, using the elevator when it is reachable, opening card-key gates, and following warp pads recorded in memory.

## Returns when

Return when the location is an outdoor map (success), when a battle or dialogue interrupts (status), or when 30 turns pass. Report the warp pairs learned, gates opened and the final position.

## Instructions

Goal: leave the current building and reach the outdoor map.

Algorithm per floor:
1) Read the game state and map data. Note the current floor, position, warps (stairs, pads, elevator door) and closed gates.
2) Search process_memory for verified warp pairs and opened gates in this building (paths like locations/<town>, warp pad logs).
3) Find the elevator door tile (usually on row 0). Try nav_to the tile directly below it, then press UP to enter. If nav_to arrives, go to step 6.
4) If nav_to returns 'no path', do not retry the same target. Find closed gates next to your reachable region. If you hold the CARD KEY, nav_to the walkable tile beside the gate, face the gate and press A to open it, then retry the elevator. Otherwise list the warp pads and stairs reachable from your region. Prefer ones that memory says lead to a lower floor or to a floor where the elevator is known to be reachable. Take one, then repeat from step 1 on the new floor.
5) After every warp, log the pair to memory as 'src floor (x,y) -> dst floor (x,y)'. Never take the same pad twice in a row; that is a ping-pong loop.
6) Inside the elevator: walk to the floor panel, press A, choose the lowest floor (1F), and confirm. Then walk out through the door and down to the building's exit mat on 1F. Step onto it and press DOWN until the location changes to an outdoor map.

If a battle starts, return immediately with status 'battle' so the orchestrator can call battle_handler. Keep each turn to one action-producing tool call.
