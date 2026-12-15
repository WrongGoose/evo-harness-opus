"""bag_cursor_memory_no_recheck_rule

RULE: In Pokemon Red the bag (and START menu) remembers the last cursor position, so 'ITEM, slot N, A' can land on a TM or HM and trigger a 'Teach X?' prompt. Before pressing A on an item, press UP enough times to reach the top of the list and verify the item name on screen. Once you have confirmed an item is absent (for example no POTION), record that fact and NEVER reopen the bag to look for it again until you have bought or found more. When poisoned with no cures, flee every wild battle and walk straight to the next warp or exit. Do not spend turns re-deriving screen-to-tile geometry: run a reachability check and path walk (REACH/PATH or a bfs goto skill) right away.

effectiveness: high
"""
