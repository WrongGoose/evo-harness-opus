"""battle_spam_first_move

Auto-battle: presses A repeatedly through battle text, the FIGHT menu and the move menu, using the move under the cursor (the first move / last-used move, e.g. TACKLE). It continues until the battle ends and post-battle text clears. It stops early and returns control on prompts that need a decision: learning a new move or deleting a move, nicknaming, or switching Pokemon after a faint. It also stops if the player's HP percentage falls below args['min_hp_pct'] (default 0 = never). args: {'max_presses': 80, 'min_hp_pct': 0}. This replaced the ~27 manual A presses used against Blue.

effectiveness: high
"""
max_presses = int(args.get('max_presses', 80))
min_hp_pct = float(args.get('min_hp_pct', 0))
stop_words = ['learn', 'delete', 'forget', 'nickname', 'use next', 'bring out', 'which pok']
log = []
reason = 'max_presses reached'
left_battle_count = 0
for i in range(max_presses):
    s = tools['get_game_state']()
    text = str(s.get('state_text', ''))
    low = text.lower()
    ctx = str(s.get('context', '')).lower()
    in_battle = ('battle' in ctx) or ('context: battle' in low) or ('in battle' in low)
    in_dialog = ('dialog' in ctx) or ('context: dialogue' in low)
    hit = [w for w in stop_words if w in low]
    if hit:
        reason = 'decision prompt: ' + hit[0]
        break
    if min_hp_pct > 0:
        m = re.search(r'(\d+)\s*/\s*(\d+)', text)
        if m and int(m.group(2)) > 0 and 100.0 * int(m.group(1)) / int(m.group(2)) < min_hp_pct:
            reason = 'hp below threshold'
            break
    if not in_battle and not in_dialog:
        left_battle_count += 1
        if left_battle_count >= 2:
            reason = 'battle over'
            break
    else:
        left_battle_count = 0
    tools['press_buttons'](buttons=['A'], reasoning='auto-battle: advance text / use highlighted move')
    log.append(i)
final = tools['get_game_state']()
result = {'stopped': reason, 'presses': len(log), 'location': final.get('location'), 'pos': final.get('player_position')}
