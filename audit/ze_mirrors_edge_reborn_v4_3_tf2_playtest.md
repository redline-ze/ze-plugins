# ze_mirrors_edge_reborn_v4_3_tf2 — playtest checklist

Only what the static audit cannot prove. Tick in game.

- [ ] Item `Unammo` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Ride the 2 fast trigger_push(es) (e.g. trigger_push hammerid 428, speed 1200): landing spots are still reachable with TF2 movement.
- [ ] Full round: zombies get released after setup, humans can't be stuck in spawn, round ends with a win (not only on the timer).
- [ ] Each stage's button chain (12 buttons): every green button can be hit/E-pressed, doors open, and zombies pressing them can't skip or break a stage.
- [ ] Ladders: climb up/down every ladder as a human and as a zombie (rlze_combat ladder movement).
- [ ] End of map: final escape/nuke kills zombies or triggers the BLU win; next round resets doors/items.

Confirm these flagged findings:

- [ ] MAJOR: momentary_rot_button is not handled by hit-to-press — momentary_rot_button 'manivela_1' hammerid 42647; mapbridge only scans func_button/func_rot_button (addons/sourcemod/scripting/rlze_mapbridge.sp:1107-1110, 1550
