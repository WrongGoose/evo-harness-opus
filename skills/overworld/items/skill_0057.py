"""bag_find_item_and_open

Open START > ITEM, press UP many times to reset the bag scroll to the top, then press DOWN one row at a time until state_text shows the cursor on args['item'] (e.g. 'HM01'). Press A to open USE/TOSS and, if args['use'] is true, A again to use it. The bag remembers its scroll position and shows only about 6 rows, so items like HM01 can be hidden below. args: item (str), use (bool, default True), menu_index (int, default 2: ITEM position in the START menu with a Pokedex).

effectiveness: medium
"""
