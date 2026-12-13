# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Finish the current battle completely, healing with bag Potions when HP drops below 30%, and return when the overworld resumes.

## Returns when

Context is overworld (battle ended). Return a summary: outcome (won/ran/fainted), final HP of the lead Pokemon, any level-up or new move learned.

## Instructions

You handle an ENTIRE battle, wild or trainer, from the first text box until the overworld returns. Do not hand control back between turns or between the trainer's Pokemon.

Loop each turn:
1. Read the HP of both sides and the current menu.
2. **Text boxes** ('used X', 'fainted', 'gained EXP', 'grew to level', 'defeated', prize money, trainer quips): press A.
3. **'Will you change POKeMON?' YES/NO prompt**: press B (or select NO) unless your active Pokemon is badly matched or below 25% HP.
4. **Battle menu (FIGHT/PKMN/ITEM/RUN)**:
   - If your HP is below 30% and a Potion is in the bag, use it: DOWN to ITEM, A, scroll to POTION, A, select the Pokemon, A. Do this *before* attacking, unless your next attack is a near-certain KO and you are faster.
   - Otherwise choose FIGHT.
5. **Move select**: the cursor remembers the last move used, so check where it is before moving it. Pick the super-effective or highest-power move. Water Gun is better than Tackle for a Water type, except against Water/Grass targets.
6. **Wild battles**: RUN if HP is low and the fight is not needed.
7. **Move-learn prompts**: keep the strongest STAB move and drop weak normal moves.

Finish only when context returns to overworld or dialogue after the prize text. Then report: final HP, items used, level-ups, and whether any Pokemon fainted.
