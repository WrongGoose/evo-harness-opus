"""advance_dialogue

Advance dialogue efficiently. Presses A repeatedly, up to args['max'] times (default 20), until the context is no longer dialogue. If the same text persists 3+ presses (e.g. a lingering 'which POKeMON do you want?'), presses B. If text is still unchanged, returns stale=True so the caller can try moving. Stops early on YES/NO or menu prompts so the caller can decide (unless args['auto_yes']). Use this instead of single A presses.

effectiveness: medium
"""
import re
mx = int((args or {}).get('max', 20))
auto_yes = bool((args or {}).get('auto_yes', False))
log = []
last = None
same = 0
stale = False
def read():
    st = tools['get_game_state']()
    t = str(st.get('state_text', ''))
    m = re.search(r'[Cc]ontext\W*\s*(\w+)', t)
    c = m.group(1).lower() if m else str(st.get('context', '')).lower()
    return c, t
presses = 0
while presses < mx:
    c, t = read()
    if 'dialog' not in c:
        break
    tl = t.lower()
    if (('yes' in tl and 'no' in tl) or 'nickname' in tl) and not auto_yes:
        log.append('choice prompt detected')
        break
    key = t[-200:]
    if key == last:
        same += 1
    else:
        same = 0
    last = key
    if same >= 3:
        tools['press_buttons'](buttons=['B'], reasoning='text unchanged; try B to close')
        presses += 1
        c2, t2 = read()
        if 'dialog' in c2 and t2[-200:] == key:
            stale = True
            log.append('stale text; caller should try moving')
            break
        same = 0
        continue
    tools['press_buttons'](buttons=['A'], reasoning='advance dialogue')
    presses += 1
c, t = read()
result = {'presses': presses, 'context': c, 'stale': stale, 'log': log}
