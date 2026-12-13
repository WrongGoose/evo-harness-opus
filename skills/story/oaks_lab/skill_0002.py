"""pick_starter_oaks_lab

In Oak's Lab, once Oak's opening dialogue has ended, picks a starter. Balls are on row y=3: Charmander x=6, Squirtle x=7, Bulbasaur x=8. Walks to the tile below the chosen ball and faces UP. Then it presses A, pages through the dex entry (A, or B if the text is stuck), answers YES to 'want ...?', and declines the nickname (DOWN+A). Args: starter ('squirtle'|'charmander'|'bulbasaur', default squirtle). Run advance_dialogue first if still in dialogue.

effectiveness: medium
"""
balls = {'charmander': 6, 'squirtle': 7, 'bulbasaur': 8}
name = str(args.get('starter', 'squirtle')).lower() if isinstance(args, dict) else 'squirtle'
tx = balls.get(name, 7)
ty = 4
log = []
for step in range(20):
    s = tools['get_game_state']()
    p = s.get('player_position') or {}
    x = p.get('x', p[0] if isinstance(p, (list, tuple)) else 0) if isinstance(p, dict) else p[0]
    y = p.get('y', 0) if isinstance(p, dict) else p[1]
    if x == tx and y == ty:
        break
    if y < ty:
        b = 'DOWN'
    elif x < tx:
        b = 'RIGHT'
    elif x > tx:
        b = 'LEFT'
    else:
        b = 'UP'
    tools['press_buttons'](buttons=[b], reasoning='walk to starter ball')
    log.append(b)
tools['press_buttons'](buttons=['UP'], reasoning='face ball')
tools['press_buttons'](buttons=['A'], reasoning='inspect ball')
prev = None
same = 0
answered_want = False
done = False
for i in range(30):
    s = tools['get_game_state']()
    t = str(s.get('state_text', ''))
    low = t.lower()
    if 'dialog' not in low:
        done = True
        break
    if re.search(r'\bYES\b', t) and re.search(r'\bNO\b', t):
        if 'nickname' in low:
            tools['press_buttons'](buttons=['DOWN', 'A'], reasoning='decline nickname')
            log.append('NICK_NO')
            done = True
            break
        else:
            tools['press_buttons'](buttons=['A'], reasoning='confirm starter YES')
            log.append('YES')
            answered_want = True
            prev = None
            continue
    if prev is not None and t == prev:
        same += 1
    else:
        same = 0
    btn = 'B' if same >= 2 else 'A'
    tools['press_buttons'](buttons=[btn], reasoning='page starter dialog')
    log.append(btn)
    if btn == 'B':
        same = 0
    prev = t
final = tools['get_game_state']()
result = {'starter': name, 'answered_yes': answered_want, 'finished': done, 'log': log, 'pos': final.get('player_position'), 'note': 'run advance_dialogue afterwards for rival dialog'}
