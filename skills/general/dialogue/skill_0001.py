"""advance_dialogue

Advances dialogue robustly. Presses A, and switches to B after the text stays the same for 2 presses (this closes stuck Pokedex entries and leftover text boxes). Stops on a YES/NO choice box (returns stopped='choice' so the caller decides), on a battle menu, or when the context is no longer dialogue. Args: max_presses (default 25).

effectiveness: low
"""
max_presses = int(args.get('max_presses', 25)) if isinstance(args, dict) else 25
log = []
prev = None
same = 0
stopped = 'max_presses'
for i in range(max_presses):
    s = tools['get_game_state']()
    t = str(s.get('state_text', ''))
    low = t.lower()
    if 'dialog' not in low:
        stopped = 'no_dialog'
        break
    if re.search(r'\bYES\b', t) and re.search(r'\bNO\b', t):
        stopped = 'choice'
        break
    if re.search(r'\bFIGHT\b', t) and re.search(r'\bRUN\b', t):
        stopped = 'battle_menu'
        break
    if prev is not None and t == prev:
        same += 1
    else:
        same = 0
    btn = 'B' if same >= 2 else 'A'
    tools['press_buttons'](buttons=[btn], reasoning='advance_dialogue: press ' + btn + (' (text unchanged)' if btn == 'B' else ''))
    log.append(btn)
    if btn == 'B':
        same = 0
    prev = t
final = tools['get_game_state']()
result = {'stopped': stopped, 'presses': log, 'pos': final.get('player_position'), 'location': final.get('location')}
