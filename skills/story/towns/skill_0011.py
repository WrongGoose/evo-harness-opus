"""pokecenter_heal

Executable Pokecenter heal. Must already stand directly below the nurse; the standard layout uses (3,3) with the nurse at (3,1), so nav_to (3,3) first. Faces UP, talks, presses A through the dialogue and the HEAL/CANCEL menu (HEAL is the default), then presses B after 'see you again' to close without re-talking. Verified in Pewter: about 9 manual steps reduced to 1.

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
