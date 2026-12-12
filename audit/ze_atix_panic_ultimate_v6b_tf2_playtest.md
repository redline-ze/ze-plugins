# ze_atix_panic_ultimate_v6b_tf2 — playtest checklist

Only what the static audit cannot prove. Tick in game.

- [ ] Boss `counter_boss_start` (HP 0, 4 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `counter_choose_boss` (HP 0, 0 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Item `Ammo Pistol` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Wind` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Zinv Knife Boss` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Freeze` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Ride the 1 fast trigger_push(es) (e.g. trigger_push 'mega_gravity_trigger' hammerid 61125, speed 1000): landing spots are still reachable with TF2 movement.
- [ ] Full round: zombies get released after setup, humans can't be stuck in spawn, round ends with a win (not only on the timer).
- [ ] Each stage's button chain (10 buttons): every green button can be hit/E-pressed, doors open, and zombies pressing them can't skip or break a stage.
- [ ] Ladders: climb up/down every ladder as a human and as a zombie (rlze_combat ladder movement).
- [ ] End of map: final escape/nuke kills zombies or triggers the BLU win; next round resets doors/items.
