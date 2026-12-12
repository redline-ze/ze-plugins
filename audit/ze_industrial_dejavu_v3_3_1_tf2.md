# ze_industrial_dejavu_v3_3_1_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 6 · MINOR 11

Source: `tf/maps/ze_industrial_dejavu_v3_3_1_tf2.bsp` on the VPS (106 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_industrial_dejavu_v3_3_1_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_industrial_dejavu_v3_3_1.bsp` (55 MB).
- FastDL `maps/ze_industrial_dejavu_v3_3_1_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Boss counter has no decrement source in the BSP | math_counter 'BossHPBarInitial' hammerid 247786 min 0 max 160 start 160: no Subtract/Add/SetValue output targets it | [NEEDS-INGAME] | Find what drives the boss HP (maybe a template-spawned hitbox outputs to it under another name). |
| MAJOR | Templated items not present when rlze_items looks for them | 11 item(s): the point_template removes the carrier at map spawn (spawnflag 1 not set) and no logic_auto re-spawns it with preserved names (spawnflag 2) before the round-start resolve: PushGunElites (point_template 'PushSpawn' hammerid 114904 sf 0; ForceSpawn from logic_case 'RandomHumanWeapon' hammerid 129492 OnCase03 delay 0); AmmoElite (point_template 'AmmoBoxTemp' hammerid 117882 sf 0; ForceSpawn from logic_case 'RandomHumanWeapon' hammerid 129492 OnCase04 delay 0); CoolrGun (point_template 'FreezeSpawn' hammerid 119416 sf 0; ForceSpawn from logic_case 'RandomHumanWeapon' hammerid 129492 On … (full list in results.csv) | [STATIC-VERIFIED] | rlze_items resolves carriers by exact name once, 1 s after round start (addons/sourcemod/scripting/rlze_items.sp:808, 236-243); copies spawned later (or renamed &0001 without sf 2) are never tracked. Needs template support (see H). |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'BossGlassWall' hammerid 340978 health 1000 | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- boss counter `bossballcounter`: min 0, max 3, start 0; 4 modifier output(s): logic_case 'BossBallCase' hammerid 334886 OnCase01 -> Add(1); logic_case 'BossBallCase' hammerid 334886 OnCase02 -> Add(1); logic_case 'BossBallCase' hammerid 334886 OnCase03 -> Add(1); math_counter 'BossBallCounter' hammerid 334960 OnHitMax -> SetValue(0)
- boss counter `bosshpbarinitial`: min 0, max 160, start 160; 0 modifier output(s): none
- boss counter `bosshpbarperplayer`: min 0, max 180, start 20; 6 modifier output(s): math_counter 'BossHPBarInitial' hammerid 247786 OnGetValue -> Add(); math_counter 'BossHPBarPerPlayer' hammerid 247790 OnHitMin -> Add(20); trigger_multiple 'GrenadeDetectingTrigger' hammerid 247802 OnStartTouch -> Subtract(20); trigger_multiple 'GrenadeDetectingTrigger' hammerid 247802 OnStartTouch -> Subtract(20); trigger_multiple 'GrenadeDetectingTrigger' hammerid 247802 OnStartTouch -> Subtract(20); func_breakable 'Boss' hammerid 247847 OnHealthChanged -> Subtract(1)
- boss counter `bosshpbarplayers`: min 0, max 512, start 0; 2 modifier output(s): math_counter 'BossHPBarPerPlayer' hammerid 247790 OnHitMin -> Subtract(1); trigger_teleport 'BossHumanTeleport' hammerid 287511 OnStartTouch -> Add(8)
- boss counter `bosshpbarplayersconstant`: min 0, max 64, start 0; 1 modifier output(s): trigger_teleport 'BossHumanTeleport' hammerid 287511 OnStartTouch -> Add(1)
- boss breakable `boss`: func_breakable, health 100000000, spawnflags 0, material 2
- func_button 'FirstSecretButton' hammerid 412775 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button 'SecretButton' hammerid 412843 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button 'SecretButton' hammerid 412882 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- 20 func_button/func_rot_button (8 unnamed), 5 start locked, 4 single-use (wait -1); ignore_buttons lists 8. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 12 named weapon_* item(s); profile has 12 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | point_servercommand runs a non-allowlisted command: exec | 12 output(s), e.g. logic_relay 'EasyMode' hammerid 107537 OnTrigger -> 'exec dejacfg/easy'; statements: 'exec dejacfg/easy', 'exec dejacfg/extreme', 'exec dejacfg/hard', 'exec dejacfg/normal'. cfg/dejacfg/easy.cfg (packed) sets 19 cvars/commands; outside allowlist and not ZR-inert: mp_roundtime \| cfg/dejacfg/extreme.cfg (packed) sets 19 cvars/commands; outside allowlist and not ZR-inert: mp_roundtime \| cfg/dejacfg/hard.cfg (packed) sets 19 cvars/commands; outside allowlist and not ZR-inert: mp_roundtime \| cfg/dejacfg/normal.cfg (packed) sets 19 cvars/commands; outside allowlist and not ZR-iner … (full list in results.csv) | [NEEDS-INGAME] | A map-driven exec runs whatever the cfg holds with server rights; blank the Command in an entity patch (TF2 needs none of these CS:S/ZR settings). |

Checked:

- 1x game_score.
- Spawns: 32 BLU (humans), 32 RED (zombies), 0 any-team.
- CS:S original: 32 CT, 32 T spawns.
- 2 filter_activator_tfteam (TeamNum {'3': 1, '2': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x64, exec x12 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Missing texture ($basetexture) | 2 file(s) in materials/decals: decalmetalmanhole003a.vtf, dict1.vtf; referenced by materials/decals/decalmetalmanhole003a.vmt [$basetexture] (+1 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/metal: metaltruss022b.vtf; referenced by materials/effects/metaltruss022b.vmt [$basetexture] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/models/props_c17: metalgear001a.vtf; referenced by materials/cs_havana/metalgear001a.vmt [$basetexture] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/models/props_industrial: warehouse_shelves.vtf; referenced by materials/models/props_industrial/warehouse_shelves.vmt [$basetexture] (model models/props_industrial/warehouse_shelf001.mdl) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/cs_office: doorknobb.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Particle effect not found in any .pcf | 1 file(s) in /: explosion_huge; referenced by info_particle_system#1481 'BossNukeBoom' (+1 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the .pcf and a maps/<map>_particles.txt manifest |
| MINOR | Missing sound file (silent) | 1 file(s) in /: soundscript:stirrer_loop; referenced by func_tracktrain#772 'Boat' hammerid 96338 [MoveSound] — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack it or add it to FastDL |
| MINOR | Packed world materials without $surfaceprop | 66 VMT(s), e.g. materials/de_train/train_bbombsite_01.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Packed particle manifest has the pre-port map name | maps/ze_industrial_dejavu_v3_3_1_particles.txt (engine loads maps/ze_industrial_dejavu_v3_3_1_tf2_particles.txt) | [STATIC-VERIFIED] | Porter: rename on pack. |

Checked:

- Lighting: LDR 3568524 B, HDR 3568524 B, 0 cubemaps, 16 overlays; checked 271 materials, 100 models, 157 static props, 69 sound refs, 18 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 2 trigger_hurt deal 150–150/s (e.g. trigger_hurt 'CoolrFreeze' hammerid 118058); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: materials/metal/metalladder001a.vmt; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 9 trigger_push (max speed 600); 0 at ≥1000 u/s.
- 12 trigger_hurt; 3 deal ≥10000.
- 18 doors/movers/trains (max speed 750).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Edict estimate close to 2048 on a full server | ≈1935 | [NEEDS-INGAME] | Watch for 'ED_Alloc: no free edicts' on a full server. |
| MINOR | Duplicate hammerids | 61 ids, e.g. 117 | [STATIC-VERIFIED] | Harmless at runtime; confuses entity patches by hammerid. |
| MINOR | Outputs target CS:S-only entities the porter stripped | 2 target(s): 'ammogiver' ← trigger_multiple 'UnliAmmo' hammerid 117257 OnStartTouch.Use (was game_player_equip); 'knifegiver' ← trigger_teleport 'Heal_A_Teleport' hammerid 122951 OnStartTouch.Use (+2 more) (was game_player_equip) | [STATIC-VERIFIED] | Dead outputs, no effect in TF2 (e.g. weapon equips); porter could drop them too. |

Checked:

- Entity lump: 1543 entities, ≈1363 networked (edict-using, heuristic); plugin adds ≈12 button + 100 breakable glow sprites + 12 item orbs; +448 for 64 players ⇒ ≈1935 of 2048 edicts. BSP 106 MB, pakfile 792 files / 92 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

No findings.

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 2 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161)
- Setup time: sm_rlze_setup_time = 30.

## H. Plugin-side

No findings.

Checked:

- Proposal: template-aware items in rlze_items (hook point_template OnEntitySpawned and resolve the carrier by name prefix) — 11 item(s) here depend on it.
- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
