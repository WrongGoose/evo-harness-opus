# Grid BFS bug: player tile 'I' not passable; avoid analysis loops

On VR1F (~step 8351-8354), the Sokoban/BFS returned empty because the player's own cell is marked 'I' in the grid, and 'I' was not in the passable set. Always treat the player tile (and 'N') as floor. Do not spend more than 2-3 consecutive steps on run_code puzzle analysis; steps 8351-8370 were ~20 turns with no movement. Prefer testing a push in-game, then re-checking the state.
