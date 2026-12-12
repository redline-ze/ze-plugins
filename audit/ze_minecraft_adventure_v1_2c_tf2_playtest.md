# ze_minecraft_adventure_v1_2c_tf2 — playtest checklist

Only what the static audit cannot prove. Tick in game.

- [ ] Boss `boss2_hp` (HP 100, 5 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `boss2_hp_backup` (HP 100, 1 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `boss2_hp_iterations` (HP 10, 1 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `boss_hp` (HP 150, 7 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `boss_hp_backup` (HP 100, 1 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `boss_hp_iterations` (HP 10, 1 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `stronghold_final_boss_hp` (HP 50, 3 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Item `Cave1 Secret Dgl Sword` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `River Axe Dgl` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Cave2 Pick Dgl1` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Heal1` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Steel Pistol` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Flint Pistol` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Fire Elites` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Block Elites` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Egg Elites` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Torch` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Torch Gun2` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Bow Dgl` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Temple Dia Elite` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Redtorch Elite4` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Redtorch Elite5` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Redtorch Elite3` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Redtorch Elite` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Redtorch Elite2` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Redtorch Elite1` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Redtorch Elite7` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Redtorch Elite8` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Redtorch Elite6` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Ride the 2 fast trigger_push(es) (e.g. trigger_push 'end_final' hammerid 1181286, speed 1000): landing spots are still reachable with TF2 movement.
- [ ] Full round: zombies get released after setup, humans can't be stuck in spawn, round ends with a win (not only on the timer).
- [ ] Each stage's button chain (33 buttons): every green button can be hit/E-pressed, doors open, and zombies pressing them can't skip or break a stage.
- [ ] Ladders: climb up/down every ladder as a human and as a zombie (rlze_combat ladder movement).
- [ ] End of map: final escape/nuke kills zombies or triggers the BLU win; next round resets doors/items.

Confirm these flagged findings:

- [ ] MAJOR: point_servercommand runs a non-allowlisted command: exec — 2 output(s), e.g. logic_auto hammerid 968260 OnMapSpawn -> 'exec minecraftconfig'; statements: 'exec MinecraftDisableSkins', 'exec minecraftconfig'. cfg/minecra
