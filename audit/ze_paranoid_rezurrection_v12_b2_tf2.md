# ze_paranoid_rezurrection_v12_b2_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 5 · MINOR 29

Source: `tf/maps/ze_paranoid_rezurrection_v12_b2_tf2.bsp` on the VPS (116 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_paranoid_rezurrection_v12_b2_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_paranoid_rezurrection_v12_b2.bsp` (79 MB).
- FastDL `maps/ze_paranoid_rezurrection_v12_b2_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Templated items not present when rlze_items looks for them | 46 item(s): the point_template removes the carrier at map spawn (spawnflag 1 not set) and no logic_auto re-spawns it with preserved names (spawnflag 2) before the round-start resolve: wpn_rocket (point_template 'temp_rocket' hammerid 172182 sf 0; no ForceSpawn found); wpn_car (point_template 'temp_car' hammerid 194330 sf 0; no ForceSpawn found); wpn_invurn (point_template 'temp_invurn' hammerid 182431 sf 0; no ForceSpawn found); wpn_sprint (point_template 'temp_sprint' hammerid 231635 sf 0; no ForceSpawn found); wpn_teleport (point_template 'temp_teleport' hammerid 205821 sf 0; no ForceSpawn f … (full list in results.csv) | [STATIC-VERIFIED] | rlze_items resolves carriers by exact name once, 1 s after round start (addons/sourcemod/scripting/rlze_items.sp:808, 236-243); copies spawned later (or renamed &0001 without sf 2) are never tracked. Needs template support (see H). |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'mode_select_break_3' hammerid 93579 health 99999999 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'mode_select_break_2' hammerid 93591 health 99999999 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'mode_select_break_1' hammerid 93603 health 99999999 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'mode_select_break_4' hammerid 840663 health 99999999 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Button starts locked and nothing unlocks it (same in CS:S) | func_button 'mode_reverse_button' hammerid 76853 spawnflags 3073; no Unlock output targets it, also locked in the original | [STATIC-VERIFIED] | Dead content in the original map; no action. |
| MINOR | Templated items that should be found at round start | 1 item(s) whose carrier stays in the world or is spawned early with preserved names: extra_knife (point_template 'template_knife' hammerid 595693 sf 1; ForceSpawn from logic_relay 'extra_knife_rlze_pickup' OnTrigger delay 0) | [NEEDS-INGAME] | Playtest pickup; later ForceSpawn copies are not tracked. |

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- 55 func_button/func_rot_button (5 unnamed), 5 start locked, 9 single-use (wait -1); ignore_buttons lists 30. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 48 named weapon_* item(s); profile has 48 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Map message sent to the console without 'say' (never shown) | logic_relay 'mode_select_relay_1' hammerid 2371157 OnTrigger -> '** LAST BRICKS BROKE AT THE SAME TIME! ** SELECTING RANDOM MODE! **' | [STATIC-VERIFIED] | Prefix with 'say ' in an entity patch if players should see it. |
| MINOR | CS:S/ZR server commands left in the map (unknown in TF2, no effect) | 9 statement(s): mp_buytime 2, mp_freezetime 5, zr_infect_mzombie_mode dynamic, zr_infect_mzombie_ratio 64, zr_infect_spawntime_max 20, zr_infect_spawntime_min 10, zr_respawn 1, zr_respawn_delay 15 | [STATIC-VERIFIED] | The current porter drops these (SERVERCMD_INERT_PREFIXES); harmless console noise until re-ported. |
| MINOR | point_clientcommand sends commands TF2 may refuse | verbs: drop | [NEEDS-INGAME] | TF2 only runs FCVAR_SERVER_CAN_EXECUTE commands from the server; check each effect (overlays, fov...) in game. |

Checked:

- 1x env_hudhint.
- 1x point_clientcommand.
- Spawns: 32 BLU (humans), 32 RED (zombies), 0 any-team.
- CS:S original: 32 CT, 32 T spawns.
- 10 filter_activator_tfteam (TeamNum {'3': 7, '2': 3}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x200, sv_friction x3, sv_airaccelerate x3, sv_accelerate x3, ** x1, mp_buytime x1, mp_roundtime x1, mp_freezetime x1, sv_gravity x1, zr_infect_spawntime_min x1, zr_infect_spawntime_max x1, zr_infect_mzombie_mode x1, zr_infect_mzombie_ratio x1, zr_respawn x1, zr_respawn_delay x1, zr_respawn_team_zombie x1 (all checked against the porter allowlist).
- point_clientcommand verbs: drop x3.

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Missing material (purple/black checker) | 2 file(s) in materials/sprites: engineer.vmt, grenademaker.vmt; referenced by env_sprite#222 'wpn_grenade_sprite' (+1 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VMT and its VTFs |
| MAJOR | Missing material (purple/black checker) | 2 file(s) in materials/sprites: glow.vmt, halo.vmt; referenced by env_sprite#375 'wpn_light_fx_2' (+1 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VMT and its VTFs from the CS:S VPK |
| MAJOR | Model material missing (purple/black model) | 1 file(s) in materials/models/lotr/singularity: decalmetalvent004a.vmt; referenced by models/lotr/singularity.mdl (1 $cdmaterials dirs tried) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the model's VMT/VTF |
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/metal: metaltruss022b.vtf; referenced by materials/metal/metaltruss022b.vmt [$basetexture] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Missing material (purple/black checker) (broken-glass overlay) | 1 file(s) in materials/glass: offwndwb_break.vmt; referenced by materials/glass/prodwndwa.vmt [$crackmaterial] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VMT and its VTFs from the CS:S VPK |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/de_inferno: spirea.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/de_train: de_train_securityguard.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 2 file(s) in models/props_lab: corkboard001.phy, frame001a.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Particle effect not found in any .pcf | 2 file(s) in /: custom_particle_046, explosion_huge; referenced by info_particle_system#238 'wpn_freezer_fx' (+1 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the .pcf and a maps/<map>_particles.txt manifest |
| MINOR | Missing sound file (silent) | 2 file(s) in /: soundscript:Music.Precache, soundscript:Sound.Precache; referenced by ambient_generic#296 'music_emitter' hammerid 724540 [message] (+1 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack it or add it to FastDL |
| MINOR | Missing texture ($bumpmap) | 1 file(s) in materials/models/player/slow/amberlyn/lotr/balrog: slow_body_bump.vtf; referenced by materials/models/player/slow/amberlyn/lotr/balrog/slow_eyes.vmt [$bumpmap] (model models/player/slow/amberlyn/lotr/balrog/balrog_rafuron_hannibal.mdl) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VTF |
| MINOR | Missing texture ($detail) | 1 file(s) in materials/detail: dt_metal1.vtf; referenced by materials/de_chateau/{cxgate.vmt [$detail] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Missing texture ($dudvmap) | 1 file(s) in materials/stone: stonefloor003a_dudv.vtf; referenced by materials/lotr/glassbrick.vmt [$dudvmap] (model models/ffvii_hielo.mdl) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VTF |
| MINOR | Missing texture ($envmap) | 1 file(s) in materials/models/garg: garg_eye_chrome.vtf; referenced by materials/models/garg/garg_eye_chrome.vmt [$envmap] (model models/garg.mdl) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VTF |
| MINOR | Missing texture ($iris) | 2 file(s) in materials/models/hostages: pupil_l.vtf, pupil_r.vtf; referenced by materials/models/hostages/eyeball_l.vmt [$iris] (model models/props/de_train/de_train_securityguard.mdl) (+1 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Missing texture ($phongexponenttexture) | 4 file(s) in materials/models/shhc/py_head: body_s.vtf, helmet_s.vtf, ph_coller_s.vtf, skirt_s.vtf; referenced by materials/models/shhc/py_head/body_def.vmt [$phongexponenttexture] (model models/shhc/py_head_cs.mdl) (+3 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VTF |
| MINOR | Missing texture ($phongexponenttexture) | 1 file(s) in materials/models/shhc/py_head/blade: blade_s.vtf; referenced by materials/models/shhc/py_head/blade/blade_def.vmt [$phongexponenttexture] (model models/shhc/w_ph_blade.mdl) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VTF |
| MINOR | Packed world materials without $surfaceprop | 34 VMT(s), e.g. materials/watersource/waterfall/waterfallfull_1024_clear.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Packed particle manifest has the pre-port map name | maps/ze_paranoid_rezurrection_v12_b2_particles.txt (engine loads maps/ze_paranoid_rezurrection_v12_b2_tf2_particles.txt) | [STATIC-VERIFIED] | Porter: rename on pack. |

Checked:

- Lighting: LDR 18684100 B, HDR 0 B, 0 cubemaps, 29 overlays; checked 206 materials, 150 models, 1513 static props, 66 sound refs, 53 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 16 trigger_hurt deal 200–8000/s (e.g. trigger_hurt 'extra_turtle_trigger_2' hammerid 154386); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: materials/metal/metalladder001a.vmt; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 51 trigger_push (max speed 12500); 19 at ≥1000 u/s.
- 41 trigger_hurt; 23 deal ≥10000.
- 26 doors/movers/trains (max speed 50000).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Outputs target CS:S-only entities the porter stripped | 2 target(s): 'global_equip_ammo' ← trigger_multiple 'wpn_ammo_trigger' hammerid 197009 OnStartTouch.Use (+5 more) (was game_player_equip); 'global_equip_knife' ← trigger_once 'mode_arena_trigger_1' hammerid 1567465 OnUser2.Use (+2 more) (was game_player_equip) | [STATIC-VERIFIED] | Dead outputs, no effect in TF2 (e.g. weapon equips); porter could drop them too. |
| MINOR | Outputs target entities missing in the CS:S original too | 1 target(s): 'extra_ladder_trigger' ← logic_relay 'extra_ladder_relay' hammerid 463259 OnSpawn.Kill | [STATIC-VERIFIED] | Pre-existing map bugs, same behaviour as CS:S; ignore unless a stage breaks. |

Checked:

- Entity lump: 1590 entities, ≈1230 networked (edict-using, heuristic); plugin adds ≈25 button + 40 breakable glow sprites + 48 item orbs; +448 for 64 players ⇒ ≈1791 of 2048 edicts. BSP 116 MB, pakfile 1249 files / 85 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | CS:S round time command not translated | logic_auto hammerid 2725604 OnNewGame -> 'mp_roundtime 9' (minutes, CS:S); TF2 ignores it, so sm_rlze_default_roundtime 900 s applies | [STATIC-VERIFIED] | The current porter rewrites it to roundtime_new 540; re-port or entity-patch. |

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 18 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161)
- Setup time: sm_rlze_setup_time = 30.

## H. Plugin-side

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Map uses game_ui (CS:S item/vehicle controls) | game_ui 'wpn_jukebox_ui' hammerid 106759, game_ui 'wpn_jugger_ui' hammerid 115617, game_ui 'wpn_synth_ui' hammerid 2575342, game_ui 'wpn_dog_ui' hammerid 129841, game_ui 'wpn_bird_ui' hammerid 1136807 | [NEEDS-INGAME] | game_ui exists in TF2, but rlze_items drives item use itself; check these controls still respond. |

Checked:

- Proposal: template-aware items in rlze_items (hook point_template OnEntitySpawned and resolve the carrier by name prefix) — 46 item(s) here depend on it.
- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
