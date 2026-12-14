"""celadon_roof_vending_buy

Buy drinks from the Celadon Mart roof vending machine at (12,2); a drink is needed to pass the Saffron gate guards. Run it on CeladonMartRoof. Route there: Mart1F elevator at (1,1) → floor panel → 5F → stairs at (12,1). Args: drink_index (0=FRESH WATER, 1=SODA POP, 2=LEMONADE; default 0); count (default 1). It walks to (12,3), faces UP, opens the menu, buys the drink and closes the dialog, repeating for count.

effectiveness: medium
"""
