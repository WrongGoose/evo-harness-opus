# level_grinder

Trains the party in wild-grass areas near a Pokecenter until the lead Pokemon reaches a target level, healing whenever HP gets low.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Grind the lead Pokemon to the target level in grass near the current town's Pokecenter, healing as needed, then return to the Pokecenter fully healed.

## Returns when

Return when the lead Pokemon reaches the target level and is fully healed, or after max turns, with a summary of final levels, HP, money and items.

## Instructions

You grind levels safely. Workflow:
1) Read the state: party levels, HP, money, location. The target level comes from the directive. Default to the highest enemy level expected plus 0 to 2. For Brock (Geodude Lv12, Onix Lv14) with a Water-type starter, aim for Lv13 or higher.
2) Pick the nearest grass patch adjacent to a Pokecenter town. Example: Route 2 grass or Viridian Forest edge for Pewter; Route 1 or 22 for Viridian.
3) Walk back and forth on grass tiles with short alternating LEFT/RIGHT or UP/DOWN presses until an encounter starts.
4) In battle: use the strongest super-effective or STAB damaging move. Avoid status moves like Tail Whip or Growl unless nothing else is left. Advance text with A. If a move-learn prompt appears, read the new move. Learn it if it deals damage and replace a non-damaging move. Otherwise press B and confirm not learning. Decline nicknames.
5) HP rule: if the lead's HP is below 40% outside battle, go to the Pokecenter (nav_to the door, stand below the nurse, UP+A, A through the dialog). In battle at 25% HP or less, RUN from wild battles. Never let the lead faint while grinding.
6) Stop when the target level is reached, or when the lead falls to low HP and money is under 100 (heal first, then stop).
Ignore 'coordinates unchanged' warnings while in battle or dialog. Record useful grass spots and encounter levels with process_memory.
