# field_item_healer

Uses a healing item (POTION/SUPER POTION) from the overworld START menu on a chosen party member, then closes all menus. Replaces the ~7-step manual menu sequence.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Cure poison/status and top up HP so the lead Pokemon can safely reach the next Pokemon Center or survive the next trainer battles.

## Returns when

Back in overworld with target HP at or above threshold, OR no healing items remain (report remaining item counts and final HP).

## Instructions

Heal and cure status in the field before travel.

1. Check party HP and status with get_game_state.
2. If any party member is PSN, use an ANTIDOTE if one is owned. Poison drains about 1 HP every 4 steps outside battle, so long walks are dangerous.
3. If no Antidote is available, work out (distance in tiles / 4) as the expected HP loss. If HP minus that loss is below 40% of max HP, or a trainer gauntlet lies on the route, use a POTION first. Otherwise plan to reach the nearest Pokemon Center directly.
4. Use items through START > ITEM: select the item, select the Pokemon, confirm, then press B to close all menus. Verify the HP change after each use.
5. Do not waste Potions on Pokemon already above 80% HP.
