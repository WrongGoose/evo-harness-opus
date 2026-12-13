"""pokecenter_heal

Full Pokecenter heal: walk to the counter (3,3), face UP, talk to the nurse, choose HEAL and finish the dialog. Use it instead of manual A presses, which took 8 steps in Pewter.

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
