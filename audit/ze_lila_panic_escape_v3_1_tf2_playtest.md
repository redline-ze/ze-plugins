# ze_lila_panic_escape_v3_1_tf2 — playtest checklist

Only what the static audit cannot prove. Tick in game.

- [ ] Boss `boss_hp` (HP 300, 10 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `heli_hp` (HP 2000, 3 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Item `Barrel` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Freeze` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Laser` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Knife Zombieboss` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Heal` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Dj Nade` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Ammo` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Ride the 1 fast trigger_push(es) (e.g. trigger_push hammerid 361317, speed 1100): landing spots are still reachable with TF2 movement.
- [ ] Full round: zombies get released after setup, humans can't be stuck in spawn, round ends with a win (not only on the timer).
- [ ] Each stage's button chain (29 buttons): every green button can be hit/E-pressed, doors open, and zombies pressing them can't skip or break a stage.
- [ ] Ladders: climb up/down every ladder as a human and as a zombie (rlze_combat ladder movement).
- [ ] End of map: final escape/nuke kills zombies or triggers the BLU win; next round resets doors/items.
