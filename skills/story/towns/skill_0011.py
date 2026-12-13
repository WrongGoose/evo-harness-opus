"""pokecenter_heal

Pokecenter heal. The agent skipped this skill and healed manually in about 6 steps at Pewter. Prefer running this, or pokecenter_heal_from_door, to save steps. Nurse is reached from (3,3) facing UP.

effectiveness: medium
"""
P = tools['press_buttons']
loc = str(tools['get_game_state']().get('location', ''))
if 'pokecenter' not in loc.lower():
    result = {'ok': False, 'reason': 'not in a pokecenter', 'location': loc}
else:
    P(buttons=['UP'], reasoning='face nurse')
    P(buttons=['A'], reasoning='talk to nurse')
    log = []
    healed = False
    for i in range(14):
        t = str(tools['get_game_state']().get('state_text', '')).lower()
        if 'see you again' in t or 'fighting fit' in t:
            healed = True
        if healed and 'see you again' in t:
            P(buttons=['B'], reasoning='close final text')
            log.append('closing')
            continue
        if i > 3 and 'dialog' not in t and 'menu' not in t:
            break
        P(buttons=['A'], reasoning='advance nurse dialog / select HEAL')
        log.append('A')
    result = {'ok': True, 'healed_seen': healed, 'steps': len(log), 'state': tools['get_game_state']().get('state_text', '')[:300]}
