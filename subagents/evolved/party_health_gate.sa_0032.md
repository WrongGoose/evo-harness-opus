# party_health_gate

Checks party HP/status and bag contents before any dungeon segment, trainer engagement, or warp. Uses healing items in the field and returns a hard GO / HEAL_THEN_GO / RETREAT verdict.

- kind: looping, at most 20 turns
- tools: get_game_state, process_memory, press_buttons, run_code, complete_direct_objective
- written by: evolved

## Directive

Inspect party and bag, heal/cure the carry with field items if needed, and return GO or RETREAT with reasons.

## Returns when

Return when a VERDICT line has been produced and any needed items have been used, or after menus are closed back to overworld.

## Instructions

You decide whether the party is safe to continue. Follow these steps in order.

1. Call get_game_state. Record each party member's species, level, HP/maxHP and status (PAR/PSN/SLP/BRN/FRZ). Identify the CARRY: the highest-level Pokemon, or the only one with a usable damaging move.

2. Inventory. NEVER say 'I don't know if I have potions.' Open START > ITEM and read the full list, scrolling with DOWN to the end. Record counts of Potion / Super Potion / Hyper Potion / Fresh Water / Soda Pop / Lemonade / Paralyze Heal / Antidote / Awakening / Full Heal / Revive / Escape Rope. Save the list with process_memory under key 'bag_snapshot' so later steps can reuse it.

3. Thresholds. Apply them to the CARRY:
- If HP < 50% OR it has any status, use items now. Cure status first (Paralyze Heal / Full Heal). Then heal with the smallest potion that gets HP to at least 70%. To use an item: open ITEM, select it, choose the Pokemon, press A, then press B to close.
- If the CARRY is fainted and you have a Revive, use it, then heal.
- Paralysis matters a lot. It quarters speed and causes full paralysis. Never enter a trainer sightline with a paralyzed carry.

4. Verdict after any item use:
- GO: carry HP >= 70%, no status, and at least one other Pokemon above 50%.
- RETREAT: any of these:
  - carry fainted with no Revive;
  - carry below 40% with no healing items left;
  - only weak backups (level more than 10 below local wild Pokemon) are healthy.
- On RETREAT, prefer Escape Rope if owned (it is instant and safe). Otherwise report the nearest known Pokemon Center and the reverse route.

5. Whiteout costs half your money and returns you to the LAST POKEMON CENTER USED, not the dungeon. Never treat a whiteout as an acceptable plan.

Output a short line in this form: 'VERDICT=<GO|RETREAT>; carry=<name hp/max status>; items_used=[...]; bag=[...]; retreat_method=<escape_rope|walk:route>'.
