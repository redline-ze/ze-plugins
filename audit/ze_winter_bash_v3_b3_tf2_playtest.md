# ze_winter_bash_v3_b3_tf2 — playtest checklist

Only what the static audit cannot prove. Tick in game.

- [ ] Boss `boss_health` (HP 300, 4 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `dynamic_hp_pika` (HP 50, 1 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `final_santa_hp` (HP 30, 2 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `santa_boss_dynamic_hp` (HP 500, 4 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `spider1_dynamic_hp` (HP 300, 3 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Boss `spider_boss_end_counter` (HP 0, 1 damage source(s)): HUD HP drops when hit with hitscan, a rocket/pipe, melee and fire; boss dies and the stage continues.
- [ ] Item `Tussari Pistol` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Super Ammo` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Super Tuuli` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Super Tuli` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Super Zm Imuri` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Super Zm Slayer` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Ice Pistol` (ability): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Radio Kranaatti` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Item `Super Zm Mersu` (gun): pick up, use (E/R/Mouse3), drop, re-pick; effect fires and cooldown shows.
- [ ] Ride the 6 fast trigger_push(es) (e.g. trigger_push 'tussari_push' hammerid 1066593, speed 1000): landing spots are still reachable with TF2 movement.
- [ ] Full round: zombies get released after setup, humans can't be stuck in spawn, round ends with a win (not only on the timer).
- [ ] Each stage's button chain (20 buttons): every green button can be hit/E-pressed, doors open, and zombies pressing them can't skip or break a stage.
- [ ] Ladders: climb up/down every ladder as a human and as a zombie (rlze_combat ladder movement).
- [ ] End of map: final escape/nuke kills zombies or triggers the BLU win; next round resets doors/items.

Confirm these flagged findings:

- [ ] MAJOR: momentary_rot_button is not handled by hit-to-press — momentary_rot_button 'cog2_rotbutton' hammerid 1461586; mapbridge only scans func_button/func_rot_button (addons/sourcemod/scripting/rlze_mapbridge.sp:1107-1110
- [ ] MAJOR: momentary_rot_button is not handled by hit-to-press — momentary_rot_button 'cog1_rotbutton' hammerid 1457224; mapbridge only scans func_button/func_rot_button (addons/sourcemod/scripting/rlze_mapbridge.sp:1107-1110
