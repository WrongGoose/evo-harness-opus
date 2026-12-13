"""pickup_adjacent_item_ball

Run this while standing next to an item ball (e.g. after nav_to to an adjacent tile). Args: x, y = the ball's coordinates. It works out the direction to the ball, presses that direction to turn (the ball blocks movement, so the player does not move), presses A to pick it up, then presses A to clear the 'found ITEM' text. This fixes the failure where A was pressed while facing the wrong way.

effectiveness: medium
"""
