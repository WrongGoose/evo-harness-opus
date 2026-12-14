"""bag_use_item_from_bottom

Opens START>ITEM, presses DOWN many times to reach CANCEL at the bottom of the bag, then moves UP args['offset_from_bottom'] rows (1 = item just above CANCEL) and presses A,A to USE it. Key items such as POKé FLUTE and SILPH SCOPE are at the end of the bag. The bag shows only 4 rows, so an item missing from the top view may still be in the bag; scroll to the end before concluding it is missing. Assumes the START menu cursor is on ITEM (args['start_cursor_down'] lets you move it first). For the POKé FLUTE, offset_from_bottom=1 in the current bag layout.

effectiveness: high
"""
