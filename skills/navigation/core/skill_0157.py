"""nav_to_ledge_aware_flee

Robust replacement for nav_to. It handles a missing 'grid' key by retrying get_map_data after B presses, and it handles one-way ledges: ledge tiles ('v','L','_') can only be entered moving DOWN. It automatically runs from wild battles mid-walk (B to clear text, then DOWN, RIGHT, A to select RUN, then A) and replans after each chunk or battle. Use it for city-to-city walks such as Route1, Route2 and Viridian, where nav_to failed with "'grid'" or 'no path'. Args: x, y, optional max_iter, chunk, blocked (string of extra blocked chars), ledges (string of ledge chars).

effectiveness: medium
"""
