# ze_atix_panic_ultimate_v6b_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 1 · MINOR 8

Source: `tf/maps/ze_atix_panic_ultimate_v6b_tf2.bsp` on the VPS (83 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_atix_panic_ultimate_v6b_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_atix_panic_ultimate_v6b.bsp` (79 MB).
- FastDL `maps/ze_atix_panic_ultimate_v6b_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Templated items not present when rlze_items looks for them | 3 item(s): the point_template removes the carrier at map spawn (spawnflag 1 not set) and no logic_auto re-spawns it with preserved names (spawnflag 2) before the round-start resolve: Item_Ammo_Pistol (point_template 'Item_Ammo_Template' hammerid 137272 sf 2; no ForceSpawn found); Item_wind_weapon (point_template 'Item_wind_template' hammerid 52971 sf 2; no ForceSpawn found); Item_freeze_weapon (point_template 'Item_freeze_template' hammerid 53271 sf 2; no ForceSpawn found) | [STATIC-VERIFIED] | rlze_items resolves carriers by exact name once, 1 s after round start (addons/sourcemod/scripting/rlze_items.sp:808, 236-243); copies spawned later (or renamed &0001 without sf 2) are never tracked. Needs template support (see H). |
| MINOR | boss_counters entry looks like a selector, not boss HP | math_counter 'counter_choose_boss' hammerid 59651 min 0 max 1 start 0; no Subtract/Add/SetValue output targets it | [STATIC-VERIFIED] | Drop it from boss_counters unless the HUD should show it. |

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- boss counter `counter_boss_start`: min 0, max 4, start 0; 4 modifier output(s): func_breakable 'crystal_3' hammerid 59016 OnBreak -> Add(1); func_breakable 'crystal_1' hammerid 58973 OnBreak -> Add(1); func_breakable 'crystal_2' hammerid 58982 OnBreak -> Add(1); func_breakable 'crystal_4' hammerid 59033 OnBreak -> Add(1)
- boss counter `counter_choose_boss`: min 0, max 1, start 0; 0 modifier output(s): none
- boss breakable `noctali_boss_break`: func_physbox_multiplayer, health 900000000, spawnflags 60416, material 2, damagefilter 'Filter_Nada' = filter_activator_class, debris→shootable
- 10 func_button/func_rot_button (1 unnamed), 3 start locked, 0 single-use (wait -1); ignore_buttons lists 3. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 4 named weapon_* item(s); profile has 4 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | CS:S/ZR server commands left in the map (unknown in TF2, no effect) | 2 statement(s): zr_ztele_zombie 1, zr_ztele_zombie_after 1 | [STATIC-VERIFIED] | The current porter drops these (SERVERCMD_INERT_PREFIXES); harmless console noise until re-ported. |

Checked:

- 4x game_text.
- 3x game_score.
- Spawns: 1 BLU (humans), 1 RED (zombies), 0 any-team.
- CS:S original: 1 CT, 1 T spawns.
- 4 filter_activator_tfteam (TeamNum {'2': 2, '3': 2}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x46, zr_ztele_zombie_after x1, zr_ztele_zombie x1 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Packed world materials without $surfaceprop | 5 VMT(s), e.g. materials/tools/toolstrigger.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Packed particle manifest has the pre-port map name | maps/ze_atix_panic_ultimate_v6b_particles.txt (engine loads maps/ze_atix_panic_ultimate_v6b_tf2_particles.txt) | [STATIC-VERIFIED] | Porter: rename on pack. |

Checked:

- Lighting: LDR 2586344 B, HDR 2586344 B, 0 cubemaps, 0 overlays; checked 36 materials, 8 models, 0 static props, 55 sound refs, 48 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

No findings.

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 17 trigger_push (max speed 1000); 1 at ≥1000 u/s.
- 13 trigger_hurt; 5 deal ≥10000.
- 7 doors/movers/trains (max speed 100).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Outputs target CS:S-only entities the porter stripped | 1 target(s): 'item_ammo_ammo' ← trigger_multiple 'Item_Ammo_Trigger' hammerid 137414 OnStartTouch.Use (was game_player_equip) | [STATIC-VERIFIED] | Dead outputs, no effect in TF2 (e.g. weapon equips); porter could drop them too. |
| MINOR | Outputs target entities missing in the CS:S original too | 6 target(s): 'explosion' ← func_button 'explode_button' hammerid 5990 OnPressed.Explode; 'fd_4' ← logic_relay 'Item_Ammo_Pistol_rlze_pickup' OnTrigger.Kill; 'run' ← func_door hammerid 6052 OnOpen.SetAnimation; 'to_1b' ← logic_relay 'logic_relay_lvl1' hammerid 53712 OnTrigger.Enable; 'tp_choose_boss' ← math_counter 'counter_choose_boss' hammerid 59651 OnHitMax.Kill; 'trackblock1' ← func_door hammerid 6052 OnOpen.StartForward | [STATIC-VERIFIED] | Pre-existing map bugs, same behaviour as CS:S; ignore unless a stage breaks. |

Checked:

- Entity lump: 495 entities, ≈432 networked (edict-using, heuristic); plugin adds ≈7 button + 39 breakable glow sprites + 4 item orbs; +448 for 64 players ⇒ ≈930 of 2048 edicts. BSP 83 MB, pakfile 147 files / 73 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Fewer BLU spawns than a full server | 1 BLU/any spawns (CS:S original had 1 CT); every player starts BLU (addons/sourcemod/scripting/rlze_core.sp:492-500); tf_avoidteammates 1 (addons/sourcemod/scripting/rlze_core.sp:281) lets teammates overlap | [NEEDS-INGAME] | Check a full server spawns without anyone stuck in world geometry. |

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 4 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | 'Use Opens' doors rely on +use | 1 func_door/func_door_rotating with spawnflag 256, e.g. func_door hammerid 6052 | [NEEDS-INGAME] | Only +use opens them (mapbridge forces tf_allow_player_use 1, addons/sourcemod/scripting/rlze_mapbridge.sp:536); confirm E opens them. |

Checked:

- Proposal: template-aware items in rlze_items (hook point_template OnEntitySpawned and resolve the carrier by name prefix) — 3 item(s) here depend on it.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
