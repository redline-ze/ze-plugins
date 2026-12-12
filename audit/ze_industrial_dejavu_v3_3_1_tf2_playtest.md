# ze_industrial_dejavu_v3_3_1_tf2 — playtest checklist

Only what the static audit cannot prove. Tick in game.

- [ ] Boss `bossballcounter` (HP 0, 4 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `bosshpbarinitial` (HP 160, 0 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `bosshpbarperplayer` (HP 20, 6 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `bosshpbarplayers` (HP 0, 2 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `bosshpbarplayersconstant` (HP 0, 1 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Item `Pushgunelites` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Ammoelite` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Coolrgun` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Lasergun` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Heal A` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Rage` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Sucker` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Lanzallamas` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Penisgun` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Hatgun` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Birdgun` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Bananagun` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Full round: zombies get released after setup, humans can't be stuck in spawn, round ends with a win (not only on the timer).
- [ ] Each stage's button chain (20 buttons): every green button can be hit/E-pressed, doors open, and zombies pressing them can't skip or break a stage.
- [ ] Ladders: climb up/down every ladder as a human and as a zombie (rlze_combat ladder movement).
- [ ] End of map: final escape/nuke kills zombies or triggers the BLU win; next round resets doors/items.

Confirm these flagged findings:

- [ ] MAJOR: Boss counter has no decrement source in the BSP — math_counter 'BossHPBarInitial' hammerid 247786 min 0 max 160 start 160: no Subtract/Add/SetValue output targets it
