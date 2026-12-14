# goto/nav2 skills DO NOT EXIST - stop calling run_skill for navigation

run_skill with skill_id 'goto' or 'nav2' returns {'error': 'Skill X not found'} every time. This was confirmed 5 times on Route 8 (steps 3351-3400). The skill is not in the library, even if it seems to be listed. Do NOT retry. Navigate with press_buttons in short segments (e.g. LEFT x4), and re-check coords after each segment. If coords don't change, you are blocked: try a perpendicular direction or detour. Trainers interrupt walks, so clear the dialogue, battle, then resume.
