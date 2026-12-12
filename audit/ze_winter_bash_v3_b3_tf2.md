# ze_winter_bash_v3_b3_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 3 · MINOR 15

Source: `tf/maps/ze_winter_bash_v3_b3_tf2.bsp` on the VPS (150 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_winter_bash_v3_b3_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_winter_bash_v3_b3.bsp` (132 MB).
- FastDL `maps/ze_winter_bash_v3_b3_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Templated items not present when rlze_items looks for them | 7 item(s): the point_template removes the carrier at map spawn (spawnflag 1 not set) and no logic_auto re-spawns it with preserved names (spawnflag 2) before the round-start resolve: super_ammo (point_template 'ammo_temp' hammerid 1042427 sf 2; no ForceSpawn found); super_tuuli (point_template 'bubble_temp' hammerid 602605 sf 2; no ForceSpawn found); super_tuli (point_template 'tuli_temp' hammerid 602605 sf 2; no ForceSpawn found); super_zm_imuri (point_template 'imuri_temp' hammerid 602605 sf 2; no ForceSpawn found); super_zm_slayer (point_template 'slayer_temp' hammerid 602605 sf 2; no Force … (full list in results.csv) | [STATIC-VERIFIED] | rlze_items resolves carriers by exact name once, 1 s after round start (addons/sourcemod/scripting/rlze_items.sp:808, 236-243); copies spawned later (or renamed &0001 without sf 2) are never tracked. Needs template support (see H). |
| MINOR | Boss-like breakable missing from boss_breakables | func_physbox 'final_santa_phys' hammerid 1126386 health 9999999 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Templated items that should be found at round start | 1 item(s) whose carrier stays in the world or is spawned early with preserved names: tussari_pistol (point_template 'tussari_template' hammerid 1066584 sf 3; no ForceSpawn found) | [NEEDS-INGAME] | Playtest pickup; later ForceSpawn copies are not tracked. |

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- boss counter `boss_health`: min 1, max 5000000, start 300; 4 modifier output(s): trigger_multiple 'Lvl2_Boss_HealthTr' hammerid 829549 OnStartTouch -> Add(600); func_physbox 'Boss2_Phys' hammerid 829083 OnDamaged -> Subtract(1); logic_relay 'santa_boss2_nade_dmg' hammerid 1371587 OnTrigger -> subtract(50); logic_relay 'santa_boss2_fire_dmg' hammerid 1375803 OnTrigger -> subtract(400)
- boss counter `dynamic_hp_pika`: min 1, max 999999, start 50; 1 modifier output(s): func_physbox 'Boss3_Phys' hammerid 959280 OnHealthChanged -> Subtract(1)
- boss counter `final_santa_hp`: min 1, max 50000, start 30; 2 modifier output(s): trigger_multiple hammerid 1126344 OnStartTouch -> Add(20); func_physbox 'final_santa_phys' hammerid 1126386 OnDamaged -> Subtract(1)
- boss counter `santa_boss_dynamic_hp`: min 1, max 50000, start 500; 4 modifier output(s): trigger_multiple 'lvl4_bosshp' hammerid 1020798 OnStartTouch -> Add(400); logic_relay 'santa_boss_fire_dmg' hammerid 1375779 OnTrigger -> subtract(400); logic_relay 'santa_boss_nade_dmg' hammerid 1186279 OnTrigger -> subtract(50); func_physbox 'santa_boss_phys' hammerid 1020648 OnDamaged -> Subtract(1) [debris collision (made shootable by sm_rlze_shootable_debris)]
- boss counter `spider1_dynamic_hp`: min 1, max 50000, start 300; 3 modifier output(s): func_physbox 'spider1_boss_phys' hammerid 963322 OnDamaged -> Subtract(1) [debris collision (made shootable by sm_rlze_shootable_debris)]; trigger_multiple hammerid 963895 OnStartTouch -> Add(600); logic_relay 'spider_boss_nade_dmg' hammerid 1186380 OnTrigger -> subtract(50)
- boss counter `spider_boss_end_counter`: min 0, max 1, start 0; 1 modifier output(s): math_counter 'spider1_dynamic_hp' hammerid 963911 OnHitMin -> Add(1)
- boss breakable `boss2_phys`: func_physbox, health 9999999, spawnflags 33792, material 2
- boss breakable `boss2_phys2`: func_physbox, health 9999999, spawnflags 33792, material 2
- boss breakable `boss3_phys`: func_physbox, health 9999999, spawnflags 32768, material 2
- boss breakable `santa_boss_phys`: func_physbox, health 9999999, spawnflags 541696, material 2, debris→shootable
- boss breakable `santa_boss_phys2`: func_physbox, health 9999999, spawnflags 33792, material 2
- boss breakable `spider1_boss_phys`: func_physbox, health 9999999, spawnflags 540672, material 2, debris→shootable
- boss breakable `spider_boss_phys`: func_physbox, health 9999999, spawnflags 525312, material 0
- 20 func_button/func_rot_button (7 unnamed), 6 start locked, 13 single-use (wait -1); ignore_buttons lists 7. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 9 named weapon_* item(s); profile has 9 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | CS:S/ZR server commands left in the map (unknown in TF2, no effect) | 4 statement(s): mp_freezetime 0, zr_infect_spawntime_max 10, zr_infect_spawntime_min 10, zr_restrict AWP | [STATIC-VERIFIED] | The current porter drops these (SERVERCMD_INERT_PREFIXES); harmless console noise until re-ported. |
| MINOR | point_clientcommand sends commands TF2 may refuse | verbs: drop | [NEEDS-INGAME] | TF2 only runs FCVAR_SERVER_CAN_EXECUTE commands from the server; check each effect (overlays, fov...) in game. |

Checked:

- 17x game_text.
- 1x env_hudhint.
- 1x game_score.
- 1x point_clientcommand.
- Spawns: 32 BLU (humans), 32 RED (zombies), 0 any-team.
- CS:S original: 32 CT, 32 T spawns.
- 2 filter_activator_tfteam (TeamNum {'2': 1, '3': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x87, sv_gravity x3, sv_accelerate x2, sv_airaccelerate x2, mp_restartgame x1, zr_restrict x1, zr_infect_spawntime_max x1, zr_infect_spawntime_min x1, mp_freezetime x1 (all checked against the porter allowlist).
- point_clientcommand verbs: drop x2.

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Missing material (purple/black checker) (broken-glass overlay) | 1 file(s) in materials/glass: offwndwb_break.vmt; referenced by materials/glass/offwndwb.vmt [$crackmaterial] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VMT and its VTFs from the CS:S VPK |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props_foliage: shrub_01a.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Particle effect not found in any .pcf | 2 file(s) in /: explosion_huge, explosion_huge_h; referenced by info_particle_system#678 'lahja_pommi_exp_particle' (+1 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the .pcf and a maps/<map>_particles.txt manifest |
| MINOR | Missing sound file (silent) | 2 file(s) in /: soundscript:floodgate_move_short, soundscript:floodgate_stop; referenced by func_movelinear#100 'lvl4_door2' hammerid 1461626 [startsound] (+3 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack it or add it to FastDL |
| MINOR | Missing sound file (silent) | 1 file(s) in sound/ambient/misc: metal_str4.wav; referenced by func_movelinear#892 'lvl1_metalli_ovi1' hammerid 972895 [startsound] (+1 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack it or add it to FastDL from the CS:S VPK |
| MINOR | Missing texture ($phongexponenttexture) | 1 file(s) in materials: hoteliteactionxxx_clickhere.vtf; referenced by materials/0023_rpg.vmt [$phongexponenttexture] (model models/dukerpg.mdl) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VTF |
| MINOR | Packed world materials without $surfaceprop | 15 VMT(s), e.g. materials/watersource/waterfall/waterfallfull_512_clear.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Packed particle manifest has the pre-port map name | maps/ze_winter_bash_v3_b3_particles.txt (engine loads maps/ze_winter_bash_v3_b3_tf2_particles.txt) | [STATIC-VERIFIED] | Porter: rename on pack. |

Checked:

- Lighting: LDR 26057288 B, HDR 0 B, 0 cubemaps, 0 overlays; checked 105 materials, 84 models, 489 static props, 79 sound refs, 15 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

No findings.

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 18 trigger_push (max speed 2000); 6 at ≥1000 u/s.
- 40 trigger_hurt; 19 deal ≥10000.
- 38 doors/movers/trains (max speed 1000).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Duplicate hammerids | 5 ids, e.g. 251432 | [STATIC-VERIFIED] | Harmless at runtime; confuses entity patches by hammerid. |
| MINOR | Outputs target CS:S-only entities the porter stripped | 1 target(s): 'equip_ammo' ← trigger_multiple 'ammot_trigger' hammerid 1042354 OnStartTouch.Use (was game_player_equip) | [STATIC-VERIFIED] | Dead outputs, no effect in TF2 (e.g. weapon equips); porter could drop them too. |

Checked:

- Entity lump: 984 entities, ≈844 networked (edict-using, heuristic); plugin adds ≈13 button + 18 breakable glow sprites + 9 item orbs; +448 for 64 players ⇒ ≈1332 of 2048 edicts. BSP 150 MB, pakfile 701 files / 113 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

No findings.

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 6 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | momentary_rot_button is not handled by hit-to-press | momentary_rot_button 'cog2_rotbutton' hammerid 1461586; mapbridge only scans func_button/func_rot_button (addons/sourcemod/scripting/rlze_mapbridge.sp:1107-1110, 1550-1551) | [NEEDS-INGAME] | Players can only turn it with +use (tf_allow_player_use 1); playtest, or add momentary_rot_button support. |
| MAJOR | momentary_rot_button is not handled by hit-to-press | momentary_rot_button 'cog1_rotbutton' hammerid 1457224; mapbridge only scans func_button/func_rot_button (addons/sourcemod/scripting/rlze_mapbridge.sp:1107-1110, 1550-1551) | [NEEDS-INGAME] | Players can only turn it with +use (tf_allow_player_use 1); playtest, or add momentary_rot_button support. |
| MINOR | Map uses game_ui (CS:S item/vehicle controls) | game_ui 'dj' hammerid 853150 | [NEEDS-INGAME] | game_ui exists in TF2, but rlze_items drives item use itself; check these controls still respond. |

Checked:

- Proposal: template-aware items in rlze_items (hook point_template OnEntitySpawned and resolve the carrier by name prefix) — 7 item(s) here depend on it.
- Proposal: profile key `extra_button_classes` (e.g. "momentary_rot_button") so mapbridge can glow/aim-press 2 momentary button(s).
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
