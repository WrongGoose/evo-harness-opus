"""advance_dialogue

Advance narration by pressing A repeatedly until dialogue ends. If the same text persists for 3 checks (e.g. a Pokedex entry), press B once to close it. Stops at YES/NO choice prompts so the agent can decide, since B or the wrong option could decline a starter or gift. args: max_iters (default 25).

effectiveness: medium
"""
max_iters = int(args.get('max_iters', 25)) if isinstance(args, dict) else 25
def read():
    s = tools['get_game_state']() or {}
    t = str(s.get('state_text', ''))
    c = str(s.get('context', '')).lower()
    return s, t, c
def in_dialog(t, c):
    if c:
        return 'dialog' in c
    return 'dialog' in t.lower()
prev = None
same = 0
status = 'max_iters'
presses = 0
for i in range(max_iters):
    s, t, c = read()
    if not in_dialog(t, c):
        status = 'dialog_ended'
        break
    up = t.upper()
    if 'YES' in up and 'NO' in up and ('?' in t):
        status = 'choice_prompt'
        break
    if t == prev:
        same += 1
    else:
        same = 0
    prev = t
    if same >= 3:
        tools['press_buttons'](buttons=['B'], reasoning='text stuck, press B to close (e.g. Pokedex entry)')
        same = 0
    else:
        tools['press_buttons'](buttons=['A'], reasoning='advance dialogue')
    presses += 1
s, t, c = read()
result = {'status': status, 'presses': presses, 'location': s.get('location'), 'pos': s.get('player_position'), 'state_text_tail': t[-300:]}
