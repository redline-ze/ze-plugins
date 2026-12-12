# ze_crashbandicoot_v2_tf2 — playtest checklist

Only what the static audit cannot prove. Tick in game.

- [ ] Boss `dynamic_hp` (HP 1, 34 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `dynamic_hp1` (HP 1, 34 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `dynamic_hp_output` (HP 1, 1 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `dynamic_hp_output1` (HP 1, 2 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Item `Super Tappo` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Ride the 12 fast trigger_push(es) (e.g. trigger_push 'pomppu_push_puolustus' hammerid 161436, speed 5000): landing spots are still reachable with TF2 movement.
- [ ] Full round: zombies get released after setup, humans can't be stuck in spawn, round ends with a win (not only on the timer).
- [ ] Each stage's button chain (22 buttons): every green button can be hit/E-pressed, doors open, and zombies pressing them can't skip or break a stage.
- [ ] Ladders: climb up/down every ladder as a human and as a zombie (rlze_combat ladder movement).
- [ ] End of map: final escape/nuke kills zombies or triggers the BLU win; next round resets doors/items.
