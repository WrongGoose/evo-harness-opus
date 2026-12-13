# field_item_healer

Uses a healing item (POTION/SUPER POTION) from the overworld START menu on a chosen party member, then closes all menus. Replaces the ~7-step manual menu sequence.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Cure poison/status first, then heal low-HP party members with bag items, and return to the overworld.

## Returns when

Back in overworld with target HP at or above threshold, OR no healing items remain (report remaining item counts and final HP).

## Instructions

You heal the party in the overworld using bag items.

PROCEDURE:
1. Call get_game_state and read the party HP/status and the bag contents.
2. Find the bag index of the needed item. Open the menu with START, select ITEM, then move to the item with exact DOWN counts in ONE press_buttons call. Press A, USE, choose the target Pokemon, and press A.

RULES:
- If any Pokemon is POISONED and you hold an Antidote, cure it FIRST. Poison drains 1 HP per 4 steps.
- Then heal any Pokemon under 50% HP with the smallest item that brings it above 80%.
- After healing, press B until the context is overworld.

NO-ITEM CASE: If the party is poisoned with no Antidote and HP is low, compute the step distance to the nearest Pokecenter. If HP minus steps/4 is less than 5, recommend a Potion first or immediate travel. Return 'needs_pokecenter' with the distance.
