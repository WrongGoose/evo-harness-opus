# nav_to 'grid' error on Route 1

verified: nav_to on Route 1 (to (10,35)) returned error "'grid'" twice, at steps 130 and 139. Both times a wild battle (Rattata Lv3) had started mid-walk; the player had moved to (14,15) and then (12,23). If nav_to returns 'grid', check for a battle first. After the battle, retry nav_to; if it fails again, walk with manual DOWN presses in short batches to the south edge (10,35), then press DOWN into Pallet Town.
