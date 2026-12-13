"""mart_buy_by_index

Buys an item at a Mart while standing in front of the clerk. Must be run while facing the clerk (e.g. CeruleanMart (2,5) facing LEFT). Args: item_index (0-based row in the BUY list; at Cerulean, POKE BALL=0 and POTION=1), qty (default 1), face (optional direction to press first, e.g. 'LEFT'). Button sequence verified at Cerulean: A, A(BUY), DOWN*idx, A, UP*(qty-1), A, A(YES), then B presses to close the menus.

effectiveness: medium
"""
